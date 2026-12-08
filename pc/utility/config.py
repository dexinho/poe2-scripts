import pyautogui
from pathlib import Path

display_width, display_height = pyautogui.size()
DISPLAY_SETTINGS = {
    "reference_width": 1920,
    "reference_height": 1080,
    "display_width": display_width,
    "display_height": display_height,
}

BASE_PATH = Path(__file__).resolve().parent.parent
FOLDER_PATHS = {
    "assets": {
        "images": {
            "main": BASE_PATH / "assets" / "images" / "main",
            "hideout": {"main": BASE_PATH / "assets" / "images" / "hideout" / "main"},
            "teleports": {
                "main": BASE_PATH / "assets" / "images" / "teleports" / "main",
                "buttons": BASE_PATH / "assets" / "images" / "teleports" / "buttons",
            },
            "market_panel": {
                "main": BASE_PATH / "assets" / "images" / "market_panel" / "main",
                "search_results": BASE_PATH
                / "assets"
                / "images"
                / "market_panel"
                / "search_results",
            },
            "inventory": {
                "main": BASE_PATH / "assets" / "images" / "inventory" / "main",
                "currencies": BASE_PATH
                / "assets"
                / "images"
                / "inventory"
                / "currencies",
            },
            "crafts": {
                "desecrate": BASE_PATH / "assets" / "images" / "crafts" / "desecrate",
                "reforging_bench": BASE_PATH
                / "assets"
                / "images"
                / "crafts"
                / "reforging_bench",
            },
            "items": BASE_PATH / "assets" / "images" / "items",
            "loading": BASE_PATH / "assets" / "images" / "loading",
            "stash": {
                "main": BASE_PATH / "assets" / "images" / "stash" / "main",
                "tabs": {
                    "currency": BASE_PATH
                    / "assets"
                    / "images"
                    / "stash"
                    / "tabs"
                    / "currency",
                    "quad": BASE_PATH / "assets" / "images" / "stash" / "tabs" / "quad",
                    "normal": BASE_PATH
                    / "assets"
                    / "images"
                    / "stash"
                    / "tabs"
                    / "normal",
                },
                "well_of_souls": BASE_PATH
                / "assets"
                / "images"
                / "stash"
                / "well_of_souls",
            },
            "npcs": {
                "doryani": {
                    "buy_or_sell_items": BASE_PATH
                    / "assets"
                    / "images"
                    / "npcs"
                    / "doryani"
                    / "buy_or_sell_items"
                },
                "gwennen": {
                    "deal": BASE_PATH
                    / "assets"
                    / "images"
                    / "npcs"
                    / "gwennen"
                    / "deal"
                },
                "ange": {
                    "currency_exchange": BASE_PATH
                    / "assets"
                    / "images"
                    / "npcs"
                    / "ange"
                    / "currency_exchange",
                    "merchant": {
                        "buying": BASE_PATH
                        / "assets"
                        / "images"
                        / "npcs"
                        / "ange"
                        / "merchant"
                        / "buying",
                        "selling": BASE_PATH
                        / "assets"
                        / "images"
                        / "npcs"
                        / "ange"
                        / "merchant"
                        / "selling",
                    },
                    "buy_or_sell_items": BASE_PATH
                    / "assets"
                    / "images"
                    / "npcs"
                    / "ange"
                    / "buy_or_sell_items",
                },
            },
        }
    }
}

IMAGE_NAMES = {
    "main": {
        "icon": "icon.png",
        "poe_character_active": "poe_character_active.png",
        "login_button": "login_button.png",
        "play_button": "play_button.png",
    },
    "hideout": {
        "main": {
            "edit_arrow_up": "edit_arrow_up.png",
            "edit_arrow_down": "edit_arrow_down.png",
        }
    },
    "teleports": {
        "main": {"logo": "logo.png"},
        "buttons": {"well_of_souls": "well_of_souls.png"},
    },
    "market_panel": {
        "main": {
            "logo": "logo.png",
            "search_button": "search_button.png",
            "leave_hideout_button": "leave_hideout_button.png",
        },
        "search_options": {},
        "search_results": {
            "travel_to_hideout_button": "travel_to_hideout_button.png",
            "market_item_exists": "market_item_exists.png",
            "specified_item_does_not_exist": "specified_item_does_not_exist.png",
        },
    },
    "npcs": {
        "doryani": {
            "buy_or_sell_items": {
                "logo": "logo.png",
                "buyback_tab": "buyback_tab.png",
                "buyback_tab_selected": "buyback_tab_selected.png",
                "exit_button": "exit_button.png",
            }
        },
        "gwennen": {
            "deal": {
                "exit_button": "exit_button.png",
                "item_craft_window": "item_craft_window.png",
                "item_highlight": "item_highlight.png",
                "logo": "logo.png",
                "refresh_shop_button": "refresh_shop_button.png",
                "purchase_window": "purchase_window.png",
                "deal_window": "deal_window.png",
            }
        },
        "ange": {
            "currency_exchange": {
                "order_completed": "order_completed.png",
                "logo": "logo.png",
            },
            "merchant": {
                "buying": {
                    "item_highlight_1": "item_highlight_1.png",
                    "item_highlight_2": "item_highlight_2.png",
                    "price_different_warning": "price_different_warning.png",
                    "regex": "regex.png",
                    "logo": "logo.png",
                },
                "selling": {
                    "item_sold_notification_x_button": "item_sold_notification_x_button.png",
                    "empty_slot_selling": "empty_slot_selling.png",
                },
            },
            "buy_or_sell_items": {
                "logo": "logo.png",
                "gold_symbol_1": "gold_symbol_1.png",
                "gold_symbol_2": "gold_symbol_2.png",
            },
        },
    },
    "inventory": {
        "main": {
            "logo": "logo.png",
            "empty_slots": "empty_slots.png",
            "empty_slot": "empty_slot.png",
        },
        "currencies": {
            "ancient_collarbone": "ancient_collarbone.png",
            "ancient_jawbone": "ancient_jawbone.png",
            "ancient_rib": "ancient_rib.png",
            "call_of_the_shadows": "call_of_the_shadows.png",
            "chaos_orb": "chaos_orb.png",
            "divine_orb": "divine_orb.png",
            "exalted_orb": "exalted_orb.png",
            "omen_of_abyssal_echoes": "omen_of_abyssal_echoes.png",
            "omen_of_bartering": "omen_of_bartering.png",
            "omen_of_dextral_necromancy": "omen_of_dextral_necromancy.png",
            "omen_of_light": "omen_of_light.png",
            "omen_of_sinistral_necromancy": "omen_of_sinistral_necromancy.png",
            "orb_of_alchemy": "orb_of_alchemy.png",
            "orb_of_annulment": "orb_of_annulment.png",
            "orb_of_chance": "orb_of_chance.png",
            "perfect_essence_of_enhancement": "perfect_essence_of_enhancement.png",
            "perfect_essence_of_the_infinite": "perfect_essence_of_the_infinite.png",
            "preserved_collarbone": "preserved_collarbone.png",
            "preserved_rib": "preserved_rib.png",
            "runic_alloy": "runic_alloy.png",
        },
    },
    "loading": {"loading_screen": "loading_screen.png"},
    "crafts": {
        "item_highlight": "item_highlight.png",
        "desecrate": {
            "desecrated_modifiers_tooltip_popup": "desecrated_modifiers_tooltip_popup.png",
            "third_choice_bottom_part": "third_choice_bottom_part.png",
            "well_of_souls_abyss_symbol_button": "well_of_souls_abyss_symbol_button.png",
            "well_of_souls_x_button": "well_of_souls_x_button.png",
            "well_of_souls_logo": "well_of_souls_logo.png",
            "well_of_souls_empty_item_slot": "well_of_souls_empty_item_slot.png",
            "well_of_souls_reveal_button": "well_of_souls_reveal_button.png",
            "well_of_souls_mountain_top_left": "well_of_souls_mountain_top_left.png",
            "well_of_souls_spiky_thin_mountain_middle_left": "well_of_souls_spiky_thin_mountain_middle_left.png",
            "well_of_souls_mountain_left_to_stash": "well_of_souls_mountain_left_to_stash.png",
        },
        "reforging_bench": {
            "logo": "logo.png",
        },
    },
    "stash": {
        "main": {"logo": "logo.png", "exit_button": "exit_button.png"},
        "well_of_souls": {
            "stash_lock": "stash_lock.png",
        },
        "tabs": {
            "currency": {
                "highlight": "highlight.png",
                "middle_slot_top_left_highlight": "middle_slot_top_left_highlight.png",
                "middle_slot_top_right_highlight": "middle_slot_top_right_highlight.png",
                "middle_slot_empty": "middle_slot_empty.png",
                "chaos_orb": "chaos_orb.png",
                "divine_orb": "divine_orb.png",
                "vaal_catalysing_infuser": "vaal_catalysing_infuser.png",
                "sibilant_catalyst": "sibilant_catalyst.png",
                "necrotic_catalyst": "necrotic_catalyst.png",
                "reaver_catalyst": "reaver_catalyst.png",
                "omen_of_bartering": "omen_of_bartering.png",
                "call_of_the_shadows": "call_of_the_shadows.png",
            },
            "quad": {
                "highlight": "highlight.png",
                "empty_slot": "empty_slot.png",
                "empty_slots": "empty_slots.png",
            },
            "normal": {
                "highlight": "highlight.png",
                "empty_slot": "empty_slot.png",
                "empty_slots": "empty_slots.png",
            },
        },
    },
}

REGIONS = {
    "main": {
        "login_button": (920, 890, 100, 100),
        "play_button": (710, 950, 100, 100),
        "poe_character_active": (1880, 1010, 40, 40),
    },
    "hideout": {
        "main": {
            "edit_arrow_up": (1140, 1030, 30, 30),
            "edit_arrow_down": (1140, 920, 30, 30),
        }
    },
    "teleports": {
        "main": {
            "logo": (920, 15, 80, 50),
        },
        "buttons": {"well_of_souls": (1850, 190, 60, 720)},
    },
    "market_panel": {
        "main": {
            "logo": (305, 20, 45, 40),
            "leave_hideout_button": (1565, 880, 80, 30),
            "search_button": (280, 820, 100, 20),
        },
        "search_options": None,
        "search_results": {"travel_to_hideout_button": (1680, 200, 50, 850)},
    },
    "npcs": {
        "doryani": {
            "buy_or_sell_items": {
                "logo": (610, 175, 30, 30),
                "buyback_tab": (615, 245, 50, 30),
                "exit_button": (935, 185, 30, 30),
            }
        },
        "gwennen": {
            "deal": {
                "exit_button": (930, 180, 50, 50),
                "refresh_shop_button": (920, 855, 50, 50),
                "item_craft_window": (590, 360, 50, 50),
                "area": (300, 270, 640, 640),
                "logo": (620, 180, 20, 20),
                "deal_window": (618, 318, 20, 20),
                "purchase_window": (618, 318, 20, 20),
            }
        },
        "ange": {
            "currency_exchange": {
                "orders": (260, 370, 1030, 560),
                "logo": (555, 165, 400, 20),
                "market_ratio": (920, 230, 80, 18),
                "i_want": (640, 220, 175, 40),
                "i_have": (1140, 220, 175, 40),
                "popular": (735, 175, 665, 185),
                "tab_currency_text": (775, 180, 170, 35),
            },
            "merchant": {
                "buying": {
                    "regex": (495, 875, 50, 20),
                    "item_area": (305, 220, 640, 640),
                    "logo": (610, 120, 30, 25),
                    "price_different_warning": (815, 490, 100, 20),
                },
                "selling": {
                    "first_slot": (35, 183, 15, 15),
                    "item_sold_notification_x_button": (1125, 450, 200, 400),
                },
            },
            "buy_or_sell_items": {
                "logo": (600, 180, 400, 20),
                "gold_symbol_1": (100, 250, 1100, 100),
                "gold_symbol_2": (100, 400, 1100, 100),
            },
        },
    },
    "stash": {
        "tabs": {
            "currency": {
                "area": (15, 120, 650, 630),
                "middle_slot_area": (290, 365, 80, 160),
                "middle_slot_top_left_area": (290, 365, 20, 20),
                "middle_slot_top_right_area": (363, 365, 20, 20),
                "bottom_extra_slots_area": (120, 620, 340, 130),
            },
            "quad": {"area": (12, 125, 645, 645)},
            "normal": {"area": (12, 125, 645, 645)},
        },
        "main": {"logo": (325, 5, 20, 20), "exit_button": (610, 50, 35, 35)},
        "well_of_souls": {"stash_lock": (0, 0, 1920, 1080)},
    },
    "inventory": {
        "main": {
            "area": (1270, 590, 640, 260),
            "logo": (1570, 5, 30, 30),
            "empty_last_3_columns": (1690, 590, 210, 260),
        }
    },
    "loading": {"loading_screen": (1250, 850, 300, 300)},
    "crafts": {
        "desecrate": {
            "options_area": (380, 500, 500, 230),
            "desecrated_modifiers_tooltip_popup": (340, 250, 500, 500),
            "third_choice_bottom_part": (540, 715, 200, 25),
            "well_of_souls_abyss_symbol_button": (400, 115, 1000, 280),
            "well_of_souls_x_button": (730, 208, 25, 25),
            "well_of_souls_logo": (600, 205, 60, 25),
            "well_of_souls_empty_item_slot": (595, 333, 60, 60),
            "well_of_souls_reveal_button": (600, 755, 100, 25),
            "well_of_souls_mountain_top_left": (10, 10, 500, 500),
            "well_of_souls_mountain_left_to_stash": (600, 400, 200, 200),
            "well_of_souls_spiky_thin_mountain_middle_left": (330, 100, 150, 150),
        },
        "reforging_bench": {"logo": (600, 140, 50, 50)},
    },
}

STARTING_POSITIONS = {
    "screen": {
        "top": (0, 0, 1920, 20),
        "left": (0, 0, 20, 1080),
        "all": (0, 0, 1920, 1080),
    },
    "market_panel": {
        "search_button": (200, 820, 465, 835),
    },
    "teleports": {
        "buttons": {"waypoint": (910, 470, 1010, 510)},
    },
    "stash": {
        "main": {
            "bottom_side": (32, 765, 645, 855),
            "position": (1100, 385, 1160, 425),
            "exit_button": (620, 60, 635, 72),
        },
        "guild": {"position": (720, 390, 790, 450)},
        "well_of_souls": {"position": (690, 260, 720, 290)},
        "tabs": {
            "first_tab": (695, 100, 730, 105),
            "currency": {
                "middle_slot": (300, 400, 370, 520),
                "middle_slot_right_side": (380, 345, 540, 620),
                "middle_slot_left_side": (215, 350, 290, 620),
                "extra_slots_first_slot": (130, 632, 171, 673),
            },
            "normal": {
                "first_slot": (30, 140, 60, 165),
                "middle_area": (230, 335, 440, 540),
            },
            "quad": {"first_slot": (22, 132, 35, 145)},
        },
    },
    "npcs": {
        "gwennen": {
            "position": (785, 333),
            "buy_button": (625, 755),
            "take_item_button": (450, 750),
            "refresh_shop_button": (950, 880),
            "area": {
                "first_slot": (337, 298),
            },
        },
        "doryani": {
            "position": (900, 225, 930, 295),
            "buy_or_sell": {"first_slot": (315, 280, 360, 320)},
        },
        "ange": {
            "position": (1160, 480, 1195, 550),
            "merchant": {
                "selling": {"first_slot": (20, 165, 65, 210)},
                "buying": {
                    "price_different_warning_ok_button": (705, 555, 815, 580),
                    "price_different_warning_cancel_button": (1100, 555, 1215, 580),
                    "top_side_of_merchant_items_area": (290, 175, 945, 215),
                    "left_side_of_merchant_items_area": (190, 210, 280, 880),
                    "right_side_of_merchant_items_area": (970, 135, 1100, 870),
                },
            },
            "buy_and_sell_items": {"area": (980, 560, 985, 565)},
            "currency_exchange": {
                "i_want": (605, 225, 810, 255),
                "i_have": (1110, 225, 1410, 255),
                "found_currency": (740, 180, 940, 210),
                "tabs": {"popular": (530, 190, 690, 215)},
                "search_x_button": (1390, 110, 1400, 120),
            },
        },
    },
    "inventory": {
        "main": {
            "first_slot": (1278, 594, 1315, 635),
            "left_area": (1290, 610, 1420, 840),
            "left_side_of_inventory": (1180, 590, 1250, 900),
        }
    },
    "crafts": {
        "desecrate": {
            "well_of_souls_confirm_button": (547, 746, 705, 775),
            "well_of_souls_reveal_button": (547, 746, 705, 775),
            "well_of_souls_reroll_button": (853, 747, 885, 777),
            "well_of_souls_item_slot": (577, 265, 673, 466),
            "well_of_souls_logo": (550, 200, 670, 240),
            "left_side_of_desecrate_options": (255, 333, 370, 800),
            "top_side_of_desecrate_options": (400, 240, 860, 465),
            "right_side_of_desecrate_options": (910, 330, 1120, 740),
            "bottom_side_of_desecrate_options": (390, 789, 880, 870),
            "middle_of_desecrate_options": (425, 515, 855, 700),
            "left_side_of_reroll_button": (800, 740, 840, 777),
        },
        "reforging_bench": {
            "position": (775, 330, 830, 360),
            "reforge_button": (550, 850, 700, 875),
            "reforging_result_slot": (580, 310, 670, 510),
            "exit_button": (870, 175, 880, 185),
        },
    },
}

PIXEL_SIZES = {
    "inventory": {"slot": (52, 52)},
    "stash": {
        "tab": (130, 24),
        "tabs": {"quad": {"slot": (26, 26)}, "normal": {"slot": (53, 53)}},
    },
    "currency_exchange": {"slot": (52, 52), "order": (330, 100)},
    "npcs": {"doryani": {"buy_or_sell": {"slot": (52, 52)}}},
}

HIDEOUT_OWNERS = {
    "korozijaroa": "shoreline hideout",
    "": "canal hideout",
}

HOTKEYS = {
    "market_panel": ["`"],
    "inventory": ["ctrl", "e"],
    "move_up": ["w"],
    "move_down": ["s"],
    "move_left": ["a"],
    "move_right": ["d"],
    "dodge_roll": ["space"],
}

BUY_FROM_MARKET_DATA = [
    {
        "regex": '"heavy belt" "rarity: normal" "i.*vel:" "~b/o ([0-9]|(1|2)[0-9]) exa"',  # e
        "item_size": (1, 1),  # e
        "max_items_to_buy": 5,  # e
        "max_teleport_attempts": 50,  # e
        "stash": {
            "tabs": {
                "purchased_items": [
                    {"index": 2, "type": "normal", "is_full": False},  # e  # e
                    {"index": 2, "type": "normal", "is_full": False},  # e  # e
                ],
            }
        },
        "process": {
            "location": "hideout",
            "activity": "ready_to_start_buying_items",
        },
        "regex_used": False,
        "items_bought_count": 0,
        "teleport_attempts_count": 0,
        "mouse_movement_duration": 0.1,
    },
    {
        "regex": '"heavy belt" "rarity: normal" "i.*vel:" "~b/o ([0-9]|(1|2)[0-9]) exa"',  # e
        "item_size": (1, 1),  # e
        "max_items_to_buy": 5,  # e
        "max_teleport_attempts": 50,  # e
        "stash": {
            "tabs": {
                "purchased_items": [
                    {"index": 2, "type": "normal", "is_full": False},  # e  # e
                    {"index": 2, "type": "normal", "is_full": False},  # e  # e
                ],
            }
        },
        "process": {
            "location": "hideout",
            "activity": "ready_to_start_buying_items",
        },
        "regex_used": False,
        "items_bought_count": 0,
        "teleport_attempts_count": 0,
        "mouse_movement_duration": 0.1,
    },
]

CURRENCY_SLAM_DATA = {
    "craft_targets": [
        {
            "craft_currency": "chaos orb",
            "regex": "spirit|spell",
            "items_crafted": 0,
            "max_craft_currency_available": 30000,
            "max_items_to_craft": 5,
            "craft_currency_used_count": 0,
            "item_size": (1, 1),
            "first_inventory_item_number": 0,
        },
        {
            "craft_currency": "chaos orb",
            "regex": "spirit|spell",
            "items_crafted": 0,
            "max_craft_currency_available": 30000,
            "max_items_to_craft": 5,
            "craft_currency_used_count": 0,
            "item_size": (1, 1),
            "first_inventory_item_number": 0,
        },
    ],
    "slow_craft_currencies": ["chaos orb", "divine orb"],
    "craft_pause_threshold": 3000,
    "craft_tired_threshold": 2500,
    "craft_click_delay": 0.02,
    "craft_currency_used_count_checkpoint": 5,
    "random_pause_limit": 0,
    "random_pause_delay": 0,
    "random_craft_flag": 0,
    "random_tiny_mouse_movement": 0,
    "craft_started": False,
    "craft_targets_index": 0,
    "stash": {
        "tabs": {
            "currency": {
                "crafting_mats": [{"index": 0, "is_empty": False}],
            },
            "normal": {
                "blank_items": [{"index": 5, "is_empty": False}],
                "finished_items": [{"index": 5, "is_empty": False}],
            },
        }
    },
}

CURRENCY_DATA = {
    # --- general orbs ---
    "mirror_of_kalandra": {"stack_size": 10, "source": "general"},
    "orb_of_alchemy": {"stack_size": 20, "source": "general"},
    "regal_orb": {"stack_size": 20, "source": "general"},
    "greater_regal_orb": {"stack_size": 20, "source": "general"},
    "perfect_regal_orb": {"stack_size": 20, "source": "general"},
    "exalted_orb": {"stack_size": 20, "source": "general"},
    "greater_exalted_orb": {"stack_size": 20, "source": "general"},
    "perfect_exalted_orb": {"stack_size": 20, "source": "general"},
    "chaos_orb": {"stack_size": 20, "source": "general"},
    "greater_chaos_orb": {"stack_size": 20, "source": "general"},
    "perfect_chaos_orb": {"stack_size": 20, "source": "general"},
    "divine_orb": {"stack_size": 20, "source": "general"},
    "orb_of_annulment": {"stack_size": 20, "source": "general"},
    "orb_of_chance": {"stack_size": 20, "source": "general"},
    "vaal_orb": {"stack_size": 20, "source": "general"},
    "gemcutters_prism": {"stack_size": 20, "source": "general"},
    "glassblowers_bauble": {"stack_size": 20, "source": "general"},
    "orb_of_augmentation": {"stack_size": 30, "source": "general"},
    "orb_of_transmutation": {"stack_size": 40, "source": "general"},
    "blacksmiths_whetstone": {"stack_size": 40, "source": "general"},
    "armourers_scrap": {"stack_size": 40, "source": "general"},
    "scroll_of_wisdom": {"stack_size": 40, "source": "general"},
    # --- Essences ---
    "perfect_essence_of_enhancement": {"stack_size": 10, "source": "essence"},
    "perfect_essence_of_the_infinite": {"stack_size": 10, "source": "essence"},
    "runic_alloy": {"stack_size": 10, "source": "essence"},
    # --- Abyss ---
    "omen_of_sinistral_necromancy": {"stack_size": 10, "source": "abyss"},
    "omen_of_dextral_necromancy": {"stack_size": 10, "source": "abyss"},
    "omen_of_abyssal_echoes": {"stack_size": 10, "source": "abyss"},
    "omen_of_light": {"stack_size": 10, "source": "abyss"},
    "ancient_jawbone": {"stack_size": 10, "source": "abyss"},
    "ancient_collarbone": {"stack_size": 10, "source": "abyss"},
    "ancient_rib": {"stack_size": 10, "source": "abyss"},
    "preserved_collarbone": {"stack_size": 20, "source": "abyss"},
    # --- Ritual ---
    "omen_of_bartering": {"stack_size": 10, "source": "ritual"},
    "omen_of_whittling": {"stack_size": 10, "source": "ritual"},
    "omen_of_dextral_erasure": {"stack_size": 10, "source": "ritual"},
    "omen_of_dextral_annulment": {"stack_size": 10, "source": "ritual"},
    "omen_of_sinistral_erasure": {"stack_size": 10, "source": "ritual"},
    "omen_of_sinistral_annulment": {"stack_size": 10, "source": "ritual"},
}


DESECRATE_DATA = [
    {
        "modifier": {
            "desired": "spell|life|mana|spirit",  # e
            "avoid": "increased global armour, evasion and energy",  # e
        },
        "currencies": {
            "use": [
                {
                    "name": "runic_alloy",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
                {
                    "name": "preserved_collarbone",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
            ],
            "activate": [
                {
                    "name": "omen_of_sinistral_necromancy",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
                {
                    "name": "omen_of_abyssal_echoes",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
            ],
        },
        "max_items_to_desecrate": 8,  # e
        "max_desecrate_attempts": 500,  # e
        "max_items_in_inventory": 1,  # e
        "max_craft_currency_stack_size_in_inventory": 20,  # e
        "item_size": (1, 1),  # e
        "stash": {
            "tabs": {
                "craft_currencies": [
                    {"index": 0, "type": "currency", "is_empty": False}  # e  # e
                ],
                "blank_items": [
                    {
                        "index": 1,
                        "items": 8,
                        "type": "normal",
                        "moved": 0,
                    },  # e  # e  # e
                ],
                "finished_items": [
                    {"index": 3, "type": "normal", "is_full": False},  # e  # e
                    {"index": 3, "type": "normal", "is_full": False},  # e  # e
                ],
            }
        },
        "random_desecrate_attempt_pause": 20,
        "session_items_desecrated": 0,
        "session_desecrate_attempt_count": 0,
        "total_items_desecrated": 0,
        "total_desecrate_attempt_count": 0,
        "items_in_inventory_count": 0,
        "mouse_movement_duration": 0.08,  # e
        "process": {
            "location": "hideout",
            "activity": "ready_to_teleport_to_well_of_souls",
        },
        "is_craft_finished": False,
        "maximum_sessions_attempts": 200,
        "reroll_desecrate_mods_available": True,
        "log_file_name": "desecrate_attempts.json",
        "item_class": "",
        "desecrate_currency": "",
    },
    {
        "modifier": {
            "desired": "spell|life|mana|spirit",  # e
            "avoid": "increased global armour, evasion and energy",  # e
        },
        "currencies": {
            "use": [
                {
                    "name": "runic_alloy",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
                {
                    "name": "preserved_collarbone",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
            ],
            "activate": [
                {
                    "name": "omen_of_sinistral_necromancy",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
                {
                    "name": "omen_of_abyssal_echoes",  # e
                    "inventory": {
                        "stack_size": 0,
                        "positions": [],
                    },
                    "stash": {"is_available": True},
                },
            ],
        },
        "max_items_to_desecrate": 8,  # e
        "max_desecrate_attempts": 500,  # e
        "max_items_in_inventory": 1,  # e
        "max_craft_currency_stack_size_in_inventory": 20,  # e
        "item_size": (1, 1),  # e
        "stash": {
            "tabs": {
                "craft_currencies": [
                    {"index": 0, "type": "currency", "is_empty": False}  # e  # e
                ],
                "blank_items": [
                    {
                        "index": 2,
                        "items": 8,
                        "type": "normal",
                        "moved": 0,
                    },  # e  # e  # e
                ],
                "finished_items": [
                    {"index": 3, "type": "normal", "is_full": False},  # e  # e
                ],
            }
        },
        "random_desecrate_attempt_pause": 20,
        "session_items_desecrated": 0,
        "session_desecrate_attempt_count": 0,
        "total_items_desecrated": 0,
        "total_desecrate_attempt_count": 0,
        "items_in_inventory_count": 0,
        "mouse_movement_duration": 0.08,  # e
        "process": {
            "location": "hideout",
            "activity": "ready_to_teleport_to_well_of_souls",
        },
        "is_craft_finished": False,
        "maximum_sessions_attempts": 200,
        "reroll_desecrate_mods_available": True,
        "log_file_name": "desecrate_attempts.json",
        "item_class": "",
        "desecrate_currency": "",
    },
]


# GENERATE_GOLD_DATA = {
#     "action_delay": 0.0102,
#     "is_characater_active": False,
#     "is_search_active": False,
#     "is_hideout_changed": False,
#     "is_game_focused": False,
#     "total_items_bought": total_items_bought,
#     "refresh_shop_trehshold": refresh_shop_trehshold,
#     "item_purchase_quantity": item_purchase_quantity,
#     "hideout_refresh_treshold": hideout_refresh_treshold,
#     "hideout_owner_name": "djumbircic",
#     "hideout_owner_name_backup": "telroy",
#     "gold_tab_slot_position": 0,
# }
