class Tags:
    def __init__(self):
        self.type = ["boss", "miniboss", "elite", "normal", "store",
                     "interactable", "background"]

        self.movement_type = ["walking", "crawling", "flying", "dragging",
                               "swimming", "leaping","hopping", "lunging",
                              "climbing"]

        self.hostility = ["hostile", "retaliatory", "passive"]

        self.effects = ["enraged", "invulnerable", "attack_collides",
                        "can_damage", "can_stand_on","contact_damage",
                        "drops_loot"]

class Entities:
    class Crab:
        def __init__(self):
            self.tags = ["normal", "walking", "retaliatory", "contact_damage",
                 "drops_loot"]
            self.health = 5
            self.damage = 1

crab = Entities.Crab()
tags = Tags()

true_tags = {}
for category in ["type", "movement_type", "hostility", "effects"]:
    tag_list = getattr(tags, category)
    true_tags[category] = [tag for tag in tag_list if tag in crab.tags]
    print(true_tags)