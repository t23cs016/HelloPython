# ...existing code...
import random
from typing import Literal

HANDS = {0: "グー", 1: "チョキ", 2: "パー"}
Hand = Literal[0, 1, 2]


def random_hand() -> int:
    return random.randint(0, 2)


def hand_str(h: int) -> str:
    return HANDS[h]


def _a_beats_b(a: int, b: int) -> bool:
    return (a - b) % 3 == 2


def judge(a: int, b: int) -> str:
    if a == b:
        return "引き分け"
    return "Aの勝ち" if _a_beats_b(a, b) else "Bの勝ち"


def duel_print(a: int, b: int, name_a: str = "A", name_b: str = "B") -> str:
    return f"{name_a}の手：{hand_str(a)} v.s. {name_b}の手：{hand_str(b)} → {judge(a, b)}"


if __name__ == "__main__":
    # ランダムな1回戦の例
    a1 = random_hand()
    b1 = random_hand()
    a2 = random_hand()
    b2 = random_hand()

    print(duel_print(a1, b1))
    print(duel_print(a2, b2))

