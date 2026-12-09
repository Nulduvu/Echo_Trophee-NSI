import json

level: dict = json.load(open("assets/levels/level_0.json", "r+"))
level_name: str = level["name"]
maze: list[list[int]] = level["maze"]
spawn_point: list[int] = level["spawn_point"]
end_point: list[int] = level["end_point"]
case_size: int = level["case_size"]

death_counter: int = 0
