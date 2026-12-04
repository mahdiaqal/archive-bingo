import hashlib
import json
import re
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
COORDINATE = "mahdiaqal/archive-bingo/" + "a" * 40 + "/fixtures/field-notes.json"
URL = "https://raw.githubusercontent.com/" + COORDINATE
BODY = (ROOT / "fixtures" / "field-notes.json").read_bytes()
DIGEST = hashlib.sha256(BODY).hexdigest()


@pytest.fixture
def game(direct_deploy):
    game = direct_deploy(str(ROOT / "contracts/ArchiveBingo.py"), COORDINATE, DIGEST)
    return game, sys.modules[type(game._instance).__module__]


def mock(vm, labels, body=BODY):
    vm.clear_mocks()
    vm.mock_web(re.escape(URL) + "$", {
        "method": "GET",
        "response": {"status": 200, "headers": {}, "body": body},
    })
    vm.mock_llm(".*ARCHIVE BINGO EVIDENCE CHECK.*", json.dumps({"labels": labels}))


def test_atomic_mixed_play_then_shared_line(game, direct_vm):
    contract, _ = game
    mock(direct_vm, ["UNSUPPORTED", "SUPPORTED"])
    result = contract.play("[[0,9],[1,1]]")
    assert result["status"] == "REJECTED"
    assert direct_vm.run_validator()
    assert contract.get_board()["mask"] == 0

    mock(direct_vm, ["SUPPORTED", "SUPPORTED"])
    result = contract.play("[[1,1],[0,0]]")
    assert direct_vm.run_validator()
    assert result["pairs"] == [[0, 0], [1, 1]]
    assert result["new_lines"] == []
    assert contract.get_board()["mask"] == 3

    mock(direct_vm, ["SUPPORTED"])
    result = contract.play("[[2,2]]")
    assert direct_vm.run_validator()
    assert result["new_lines"] == [[0, 1, 2]]
    board = contract.get_board()
    assert board["mask"] == 7
    assert board["lines"] == [[0, 1, 2]]
    assert board["first_bingo"] == board["claims"][2]["player"]
    assert [claim["text"] for claim in board["claims"]] == json.loads(BODY)["passages"][:3]


def test_validator_rejects_changed_labels_and_bytes(game, direct_vm):
    contract, _ = game
    mock(direct_vm, ["SUPPORTED"])
    contract.play("[[0,0]]")
    assert direct_vm.run_validator()
    mock(direct_vm, ["UNKNOWN"])
    assert not direct_vm.run_validator()
    mock(direct_vm, ["SUPPORTED"], BODY + b" ")
    assert not direct_vm.run_validator()


def test_unknown_rejected_and_passages_are_exclusive(game, direct_vm):
    contract, _ = game
    mock(direct_vm, ["UNKNOWN"])
    assert contract.play("[[0,0]]")["status"] == "REJECTED"
    assert contract.get_board()["claims"] == []
    mock(direct_vm, ["SUPPORTED"])
    contract.play("[[0,0]]")
    with direct_vm.expect_revert("Square or passage already claimed"):
        contract.play("[[1,0]]")
    with direct_vm.expect_revert("Square or passage already claimed"):
        contract.play("[[0,1]]")


@pytest.mark.parametrize(("move", "message"), [
    ("[]", "Expected one to three"),
    ("[[0,0],[0,1]]", "requires distinct"),
    ("[[0,0],[1,0]]", "requires distinct"),
    ("[[true,0]]", "Expected one to three"),
])
def test_invalid_play_rejected(game, direct_vm, move, message):
    contract, _ = game
    with direct_vm.expect_revert(message):
        contract.play(move)
    assert contract.get_board()["mask"] == 0


def test_all_512_boards_report_exact_completed_lines(game):
    _, module = game
    patterns = [
        [1, 1, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 1, 1],
        [1, 0, 0, 1, 0, 0, 1, 0, 0], [0, 1, 0, 0, 1, 0, 0, 1, 0], [0, 0, 1, 0, 0, 1, 0, 0, 1],
        [1, 0, 0, 0, 1, 0, 0, 0, 1], [0, 0, 1, 0, 1, 0, 1, 0, 0],
    ]
    weights = [sum(value << i for i, value in enumerate(pattern)) for pattern in patterns]
    for board in range(512):
        expected = [[i for i, value in enumerate(pattern) if value]
                    for weight, pattern in zip(weights, patterns) if board & weight == weight]
        assert module.completed_lines(board) == expected
