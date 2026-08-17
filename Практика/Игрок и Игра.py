"""Создай два класса, которые взаимодействуют друг с другом.
Класс Player:
Атрибуты:
name: str — имя игрока
health: int — здоровье (по умолчанию 100)
score: int — очки (по умолчанию 0)
Методы:
take_damage(damage: int) -> None — получить урон
Уменьшить health на damage
Если health < 0, установить в 0
add_score(points: int) -> None — добавить очки
is_alive() -> bool — вернуть True, если health > 0
get_info() -> str — вернуть строку вида "Игрок: Alice, Здоровье: 80, Очки: 150"
Класс Game:
Атрибуты:
name: str — название игры
players: list[Player] — список игроков (по умолчанию пустой)
Методы:
add_player(player: Player) -> None — добавить игрока
attack(attacker: Player, defender: Player, damage: int) -> None — атака
attacker получает damage // 2 очков (бонус за атаку)
defender получает урон через take_damage(damage)
Вывести "Alice атакует Bob! Bob получает 20 урона"
get_winner() -> Player | None — вернуть игрока с максимальным здоровьем
Если все мертвы — вернуть None
"""


class Player:
    def __init__(self, name: str, health: int = 100, score: int = 0):
        self.name = name
        self.health = health
        self.score = score

    def take_damage(self, damage: int) -> None:
        if damage > self.health:
            self.health = 0
            return
        self.health -= damage

    def add_score(self, points: int) -> None:
        self.score += points

    def is_alive(self) -> bool:
        if self.health > 0:
            return True
        return False

    def get_info(self) -> str:
        return f"Игрок: {self.name}, Здоровье: {self.health}, Очки: {self.score}"


class Game:
    def __init__(self, name: str, players: list[Player] | None = None):
        self.name = name
        self.players = players if players is not None else []

    def add_player(self, player: Player) -> None:
        self.players.append(player)

    def attack(self, attacker: Player, defender: Player, damage: int) -> None:
        attacker.add_score(damage // 2)
        defender.take_damage(damage)
        print(f"{attacker.name} атакует {defender.name}! {defender.name} получает {damage} урона ")

    def get_winner(self) -> Player | None:
        if self.players == []:
            return None
        winner = max(self.players, key=lambda player: player.health)
        if winner.health == 0:
            return None
        return winner


player1 = Player("Alice")
player2 = Player("Bob")

game = Game("Battle Arena")
game.add_player(player1)
game.add_player(player2)

game.attack(player1, player2, 30)
print(player1.get_info())  # "Игрок: Alice, Здоровье: 100, Очки: 15"
print(player2.get_info())  # "Игрок: Bob, Здоровье: 70, Очки: 0"

winner = game.get_winner()
print(f"Победитель: {winner.name}")  # "Победитель: Alice"
