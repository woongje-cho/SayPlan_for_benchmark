# Re-implemented data from 3D Scene Graph dataset
# Converting data structure from graph to nested Python dictionary
# Original data is in .npz format
# Added new objects for evaluation tasks (e.g., CPU, GPU, mop, banana_peel, locker, etc.)
# Source with MIT License: https://github.com/StanfordVL/3DSceneGraph


import copy


KLICKITAT = {
    "agent": {
        "position": "living_room_21",
        "state": "hand-free"
    },
    "name": "klickitat",
    "rooms": {
        "bathroom_1": {
            "floor_number": "A",
            "items": {
                "sink_71": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 71,
                    "state": "free"
                },
                "toilet_57": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 57,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_6"
            ]
        },
        "bathroom_2": {
            "floor_number": "B",
            "items": {
                "potted plant_37": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 37,
                    "state": "free"
                },
                "potted plant_38": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 38,
                    "state": "free"
                },
                "sink_67": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 67,
                    "state": "free"
                }
            },
            "neighbor": [
                "lobby_24"
            ]
        },
        "bathroom_3": {
            "floor_number": "C",
            "items": {
                "sink_68": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 68,
                    "state": "free"
                },
                "toilet_59": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 59,
                    "state": "free"
                }
            },
            "neighbor": [
                "closet_11"
            ]
        },
        "bathroom_4": {
            "floor_number": "C",
            "items": {
                "potted plant_48": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 48,
                    "state": "free"
                },
                "sink_74": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 74,
                    "state": "free"
                },
                "toilet_58": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 58,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_9"
            ]
        },
        "bathroom_5": {
            "floor_number": "C",
            "items": {
                "potted plant_39": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 39,
                    "state": "free"
                },
                "sink_70": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 70,
                    "state": "free"
                },
                "toilet_56": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 56,
                    "state": "free"
                },
                "vase_81": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 81,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_14"
            ]
        },
        "bedroom_6": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "bathroom_1",
                "living_room_21"
            ]
        },
        "bedroom_7": {
            "floor_number": "C",
            "items": {
                "bed_52": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 52,
                    "state": "free"
                },
                "bowl_5": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 5,
                    "state": "free"
                },
                "bowl_6": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 6,
                    "state": "free"
                },
                "bowl_7": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 7,
                    "state": "free"
                },
                "bowl_8": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 8,
                    "state": "free"
                },
                "bowl_9": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 9,
                    "state": "free"
                },
                "chair_23": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 23,
                    "state": "free"
                },
                "chair_29": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 29,
                    "state": "free"
                },
                "couch_34": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 34,
                    "state": "free"
                },
                "potted plant_46": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 46,
                    "state": "free"
                },
                "potted plant_47": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 47,
                    "state": "free"
                },
                "vase_82": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 82,
                    "state": "free"
                }
            },
            "neighbor": [
                "closet_11",
                "corridor_13"
            ]
        },
        "bedroom_8": {
            "floor_number": "C",
            "items": {},
            "neighbor": [
                "corridor_14"
            ]
        },
        "bedroom_9": {
            "floor_number": "C",
            "items": {
                "bed_51": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 51,
                    "state": "free"
                },
                "book_78": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 78,
                    "state": "free"
                },
                "potted plant_35": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 35,
                    "state": "free"
                },
                "potted plant_36": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 36,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_14",
                "bathroom_4"
            ]
        },
        "closet_10": {
            "floor_number": "C",
            "items": {},
            "neighbor": [
                "closet_11"
            ]
        },
        "closet_11": {
            "floor_number": "C",
            "items": {},
            "neighbor": [
                "closet_10",
                "bedroom_7",
                "bathroom_3",
                "playroom_25"
            ]
        },
        "corridor_12": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "dining_room_17",
                "kitchen_20",
                "lobby_24",
                "living_room_22"
            ]
        },
        "corridor_13": {
            "floor_number": "C",
            "items": {},
            "neighbor": [
                "bedroom_7",
                "staircase_28"
            ]
        },
        "corridor_14": {
            "floor_number": "C",
            "items": {
                "sink_75": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 75,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_9",
                "staircase_27",
                "home_office_18",
                "bathroom_5",
                "bedroom_8"
            ]
        },
        "dining_room_15": {
            "floor_number": "A",
            "items": {
                "chair_15": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 15,
                    "state": "free"
                },
                "chair_16": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 16,
                    "state": "free"
                },
                "chair_17": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 17,
                    "state": "free"
                },
                "dining table_53": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 53,
                    "state": "free"
                }
            },
            "neighbor": [
                "living_room_21"
            ]
        },
        "dining_room_16": {
            "floor_number": "B",
            "items": {
                "chair_18": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 18,
                    "state": "free"
                },
                "chair_19": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 19,
                    "state": "free"
                },
                "chair_20": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 20,
                    "state": "free"
                },
                "chair_21": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 21,
                    "state": "free"
                },
                "chair_22": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 22,
                    "state": "free"
                },
                "dining table_54": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 54,
                    "state": "free"
                },
                "potted plant_49": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 49,
                    "state": "free"
                },
                "potted plant_50": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 50,
                    "state": "free"
                }
            },
            "neighbor": [
                "kitchen_20",
                "living_room_23"
            ]
        },
        "dining_room_17": {
            "floor_number": "B",
            "items": {
                "bowl_4": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 4,
                    "state": "free"
                },
                "cell phone_61": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "answer",
                        "carry",
                        "look at",
                        "call",
                        "text"
                    ],
                    "id": 61,
                    "state": "free"
                },
                "chair_24": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 24,
                    "state": "free"
                },
                "chair_25": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 25,
                    "state": "free"
                },
                "chair_26": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 26,
                    "state": "free"
                },
                "dining table_55": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 55,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12"
            ]
        },
        "home_office_18": {
            "floor_number": "C",
            "items": {
                "chair_30": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 30,
                    "state": "free"
                },
                "laptop_60": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "turn on",
                        "turn off",
                        "pick up",
                        "move",
                        "work on",
                        "look at"
                    ],
                    "id": 60,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_14"
            ]
        },
        "kitchen_19": {
            "floor_number": "A",
            "items": {
                "microwave_62": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "cook",
                        "heat",
                        "defrost",
                        "clean"
                    ],
                    "id": 62,
                    "state": "free"
                },
                "oven_66": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "heat",
                        "turn on",
                        "turn off",
                        "clean"
                    ],
                    "id": 66,
                    "state": "free"
                },
                "refrigerator_77": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "clean",
                        "move"
                    ],
                    "id": 77,
                    "state": "free"
                },
                "sink_69": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 69,
                    "state": "free"
                }
            },
            "neighbor": [
                "living_room_21"
            ]
        },
        "kitchen_20": {
            "floor_number": "B",
            "items": {
                "bottle_3": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "open",
                        "hold",
                        "drink from"
                    ],
                    "id": 3,
                    "state": "free"
                },
                "microwave_63": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "cook",
                        "heat",
                        "defrost",
                        "clean"
                    ],
                    "id": 63,
                    "state": "free"
                },
                "oven_64": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "heat",
                        "turn on",
                        "turn off",
                        "clean"
                    ],
                    "id": 64,
                    "state": "free"
                },
                "oven_65": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "heat",
                        "turn on",
                        "turn off",
                        "clean"
                    ],
                    "id": 65,
                    "state": "free"
                },
                "potted plant_42": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 42,
                    "state": "free"
                },
                "potted plant_43": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 43,
                    "state": "free"
                },
                "potted plant_44": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 44,
                    "state": "free"
                },
                "refrigerator_76": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "clean",
                        "move"
                    ],
                    "id": 76,
                    "state": "free"
                },
                "sink_72": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 72,
                    "state": "free"
                },
                "sink_73": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 73,
                    "state": "free"
                },
                "vase_83": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 83,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12",
                "dining_room_16"
            ]
        },
        "living_room_21": {
            "floor_number": "A",
            "items": {
                "couch_32": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 32,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_6",
                "staircase_26",
                "kitchen_19",
                "dining_room_15",
                "corridor_12"   
            ]
        },
        "living_room_22": {
            "floor_number": "B",
            "items": {
                "book_79": {
                    "accessible": True,     
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 79,
                    "state": "free"
                },
                "bowl_10": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 10,
                    "state": "free"
                },
                "chair_11": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 11,
                    "state": "free"
                },
                "chair_12": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 12,
                    "state": "free"
                },
                "chair_13": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 13,
                    "state": "free"
                },
                "chair_14": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 14,
                    "state": "free"
                },
                "couch_31": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 31,
                    "state": "free"
                },
                "vase_80": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 80,
                    "state": "free"
                }
            },
            "neighbor": [
                "staircase_26",
                "corridor_12"
            ]
        },
        "living_room_23": {
            "floor_number": "B",
            "items": {
                "chair_27": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 27,
                    "state": "free"
                },
                "chair_28": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 28,
                    "state": "free"
                },
                "couch_33": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 33,
                    "state": "free"
                },
                "potted plant_40": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 40,
                    "state": "free"
                },
                "potted plant_41": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 41,
                    "state": "free"
                },
                "vase_84": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 84,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_16",
                "lobby_24"
            ]
        },
        "lobby_24": {
            "floor_number": "B",
            "items": {
                "bench_1": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "lay on",
                        "pick up",
                        "clean"
                    ],
                    "id": 1,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12",
                "staircase_27",
                "staircase_28",
                "living_room_23",
                "bathroom_2"
            ]
        },
        "playroom_25": {
            "floor_number": "C",
            "items": {
                "sports ball_2": {
                    "accessible": True,
                    "affordance": [
                        "throw",
                        "pick up"
                    ],
                    "id": 2,
                    "state": "free"
                }
            },
            "neighbor": [
                "closet_11"
            ]
        },
        "staircase_26": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "living_room_22",
                "living_room_21"
            ]
        },
        "staircase_27": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_14",
                "lobby_24"
            ]
        },
        "staircase_28": {
            "floor_number": "B",
            "items": {
                "potted plant_45": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 45,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_13",
                "lobby_24"
            ]
        }
    }
}


LAKEVILLE = {
    "agent": {
        "position": "living_room_17",
        "state": "hand-free"
    },
    "name": "lakeville",
    "rooms": {
        "bathroom_1": {
            "floor_number": "A",
            "items": {
                "toilet_82": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 82,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_9"
            ]
        },
        "bathroom_2": {
            "floor_number": "A",
            "items": {
                "chair_57": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 57,
                    "state": "free"
                },
                "chair_59": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 59,
                    "state": "free"
                },
                "chair_60": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 60,
                    "state": "free"
                },
                "chair_70": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 70,
                    "state": "free"
                },
                "dining table_80": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 80,
                    "state": "free"
                },
                "vase_50": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 50,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_6"
            ]
        },
        "bathroom_3": {
            "floor_number": "B",
            "items": {
                "potted plant_74": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 74,
                    "state": "free"
                },
                "vase_42": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 42,
                    "state": "free"
                },
                "vase_43": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 43,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_7"
            ]
        },
        "bathroom_4": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "bedroom_8"
            ]
        },
        "bedroom_5": {
            "floor_number": "A",
            "items": {
                "bed_78": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 78,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_9"
            ]
        },
        "bedroom_6": {
            "floor_number": "A",
            "items": {
                "bed_75": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 75,
                    "state": "free"
                },
                "book_26": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 26,
                    "state": "free"
                },
                "chair_65": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 65,
                    "state": "free"
                },
                "chair_66": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 66,
                    "state": "free"
                },
                "vase_48": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 48,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_9",
                "bathroom_2"
            ]
        },
        "bedroom_7": {
            "floor_number": "B",
            "items": {
                "bed_77": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 77,
                    "state": "free"
                },
                "chair_67": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 67,
                    "state": "free"
                },
                "vase_47": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 47,
                    "state": "free"
                }
            },
            "neighbor": [
                "home_office_15",
                "corridor_11",
                "bathroom_3"
            ]
        },
        "bedroom_8": {
            "floor_number": "B",
            "items": {
                "bed_76": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 76,
                    "state": "free"
                },
                "couch_71": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 71,
                    "state": "free"
                },
                "vase_45": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 45,
                    "state": "free"
                }
            },
            "neighbor": [
                "bathroom_4",
                "corridor_11"
            ]
        },
        "corridor_10": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "living_room_18",
                "staircase_19",
                "dining_room_12"
            ]
        },
        "corridor_11": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "staircase_19",
                "bedroom_7",
                "bedroom_8"
            ]
        },
        "corridor_9": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "bedroom_5",
                "living_room_18",
                "bedroom_6",
                "bathroom_1"
            ]
        },
        "dining_room_12": {
            "floor_number": "A",
            "items": {
                "book_27": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 27,
                    "state": "free"
                },
                "book_28": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 28,
                    "state": "free"
                },
                "book_39": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 39,
                    "state": "free"
                },
                "bowl_52": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 52,
                    "state": "free"
                },
                "chair_68": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 68,
                    "state": "free"
                },
                "chair_69": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 69,
                    "state": "free"
                },
                "dining table_81": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 81,
                    "state": "free"
                },
                "vase_49": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 49,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_13",
                "kitchen_16",
                "corridor_10",
                "living_room_17"
            ]
        },
        "dining_room_13": {
            "floor_number": "A",
            "items": {
                "chair_53": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 53,
                    "state": "free"
                },
                "chair_54": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 54,
                    "state": "free"
                },
                "chair_55": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 55,
                    "state": "free"
                },
                "chair_56": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 56,
                    "state": "free"
                },
                "chair_58": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 58,
                    "state": "free"
                },
                "chair_63": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 63,
                    "state": "free"
                },
                "chair_64": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 64,
                    "state": "free"
                },
                "dining table_79": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 79,
                    "state": "free"
                },
                "vase_46": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 46,
                    "state": "free"
                }
            },
            "neighbor": [
                "living_room_18",
                "dining_room_12"
            ]
        },
        "exercise_room_14": {
            "floor_number": "A",
            "items": {
                "book_20": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 20,
                    "state": "free"
                },
                "book_21": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 21,
                    "state": "free"
                },
                "book_22": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 22,
                    "state": "free"
                },
                "book_23": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 23,
                    "state": "free"
                },
                "book_24": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 24,
                    "state": "free"
                },
                "book_25": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 25,
                    "state": "free"
                },
                "book_29": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 29,
                    "state": "free"
                },
                "book_30": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 30,
                    "state": "free"
                },
                "book_31": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 31,
                    "state": "free"
                },
                "book_32": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 32,
                    "state": "free"
                },
                "cup_40": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "drink from",
                        "hold",
                        "clean",
                        "pour in",
                        "set on"
                    ],
                    "id": 40,
                    "state": "free"
                }
            },
            "neighbor": [
                "living_room_18"
            ]
        },
        "home_office_15": {
            "floor_number": "B",
            "items": {
                "book_5": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 5,
                    "state": "free"
                },
                "book_6": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 6,
                    "state": "free"
                },
                "book_7": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 7,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_7"
            ]
        },
        "kitchen_16": {
            "floor_number": "A",
            "items": {
                "bowl_51": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 51,
                    "state": "free"
                },
                "oven_1": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "heat",
                        "turn on",
                        "turn off",
                        "clean"
                    ],
                    "id": 1,
                    "state": "free"
                },
                "refrigerator_4": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "clean",
                        "move"
                    ],
                    "id": 4,
                    "state": "free"
                },
                "sink_3": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 3,
                    "state": "free"
                },
                "toaster_2": {
                    "accessible": True,
                    "affordance": [
                        "plug",
                        "turn on",
                        "turn off"
                    ],
                    "id": 2,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_12",
                "living_room_17"
            ]
        },
        "living_room_17": {
            "floor_number": "A",
            "items": {
                "book_10": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 10,
                    "state": "free"
                },
                "book_11": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 11,
                    "state": "free"
                },
                "book_12": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 12,
                    "state": "free"
                },
                "book_13": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 13,
                    "state": "free"
                },
                "book_14": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 14,
                    "state": "free"
                },
                "book_15": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 15,
                    "state": "free"
                },
                "book_16": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 16,
                    "state": "free"
                },
                "book_17": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 17,
                    "state": "free"
                },
                "book_18": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 18,
                    "state": "free"
                },
                "book_19": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 19,
                    "state": "free"
                },
                "book_33": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 33,
                    "state": "free"
                },
                "book_34": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 34,
                    "state": "free"
                },
                "book_35": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 35,
                    "state": "free"
                },
                "book_36": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 36,
                    "state": "free"
                },
                "book_37": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 37,
                    "state": "free"
                },
                "book_38": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 38,
                    "state": "free"
                },
                "book_8": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 8,
                    "state": "free"
                },
                "book_9": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 9,
                    "state": "free"
                },
                "couch_72": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 72,
                    "state": "free"
                },
                "tv_83": {
                    "accessible": True,
                    "affordance": [
                        "turn on",
                        "turn off",
                        "look at",
                        "move",
                        "plug"
                    ],
                    "id": 83,
                    "state": "free"
                },
                "vase_41": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 41,
                    "state": "free"
                }
            },
            "neighbor": [
                "kitchen_16",
                "dining_room_12"
            ]
        },
        "living_room_18": {
            "floor_number": "A",
            "items": {
                "chair_61": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 61,
                    "state": "free"
                },
                "chair_62": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 62,
                    "state": "free"
                },
                "couch_73": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 73,
                    "state": "free"
                },
                "vase_44": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 44,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_13",
                "corridor_10",
                "exercise_room_14",
                "corridor_9"
            ]
        },
        "staircase_19": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_10",
                "corridor_11"
            ]
        }
    }
}


LINDENWOOD = {
    "agent": {
        "position": "lobby_32",
        "state": "hand-free"
    },
    "name": "lindenwood",
    "rooms": {
        "bathroom_1": {
            "floor_number": "A",
            "items": {
                "potted plant_53": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 53,
                    "state": "free"
                },
                "sink_5": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 5,
                    "state": "free"
                },
                "sink_6": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 6,
                    "state": "free"
                },
                "toilet_21": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 21,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_7",
                "closet_8"
            ]
        },
        "bathroom_2": {
            "floor_number": "A",
            "items": {
                "sink_7": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 7,
                    "state": "free"
                },
                "toilet_19": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 19,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_9"
            ]
        },
        "bathroom_3": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_10"
            ]
        },
        "bathroom_4": {
            "floor_number": "B",
            "items": {
                "toilet_18": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 18,
                    "state": "free"
                }
            },
            "neighbor": [
                "empty_room_23"
            ]
        },
        "bathroom_5": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "empty_room_21"
            ]
        },
        "bathroom_6": {
            "floor_number": "B",
            "items": {
                "toilet_20": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "clean",
                        "flush",
                        "close",
                        "open"
                    ],
                    "id": 20,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_16"
            ]
        },
        "bedroom_7": {
            "floor_number": "A",
            "items": {
                "bed_56": {
                    "accessible": True,
                    "affordance": [
                        "make",
                        "sit on",
                        "step on",
                        "lay on",
                        "move"
                    ],
                    "id": 56,
                    "state": "free"
                },
                "chair_31": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 31,
                    "state": "free"
                },
                "chair_32": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 32,
                    "state": "free"
                },
                "potted plant_48": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 48,
                    "state": "free"
                }
            },
            "neighbor": [
                "bathroom_1",
                "corridor_9"
            ]
        },
        "closet_8": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "bathroom_1"
            ]
        },
        "corridor_10": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_13",
                "bathroom_3",
                "kitchen_28"
            ]
        },
        "corridor_11": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_12",
                "kitchen_28",
                "living_room_30",
                "living_room_31"
            ]
        },
        "corridor_12": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_11",
                "kitchen_27",
                "dining_room_18"
            ]
        },
        "corridor_13": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_10",
                "corridor_14",
                "utility_room_36",
                "staircase_34"
            ]
        },
        "corridor_14": {
            "floor_number": "A",
            "items": {
                "refrigerator_9": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "clean",
                        "move"
                    ],
                    "id": 9,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_13",
                "storage_room_35",
                "kitchen_27"
            ]
        },
        "corridor_15": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_17",
                "corridor_16",
                "empty_room_22",
                "exercise_room_24"
            ]
        },
        "corridor_16": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "kitchen_29",
                "corridor_15",
                "bathroom_6",
                "empty_room_23",
                "staircase_34"
            ]
        },
        "corridor_17": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_15",
                "home_office_26",
                "staircase_33",
                "empty_room_21"
            ]
        },
        "corridor_9": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "lobby_32",
                "home_office_25",
                "bedroom_7",
                "bathroom_2"
            ]
        },
        "dining_room_18": {
            "floor_number": "A",
            "items": {
                "chair_24": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 24,
                    "state": "free"
                },
                "chair_25": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 25,
                    "state": "free"
                },
                "dining table_58": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 58,
                    "state": "free"
                },
                "potted plant_47": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 47,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12",
                "kitchen_27"
            ]
        },
        "dining_room_19": {
            "floor_number": "A",
            "items": {
                "chair_26": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 26,
                    "state": "free"
                },
                "chair_27": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 27,
                    "state": "free"
                },
                "dining table_57": {
                    "accessible": True,
                    "affordance": [
                        "sit at",
                        "lay on",
                        "pick up",
                        "move",
                        "clean",
                        "set",
                        "decorate"
                    ],
                    "id": 57,
                    "state": "free"
                },
                "potted plant_41": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 41,
                    "state": "free"
                },
                "potted plant_42": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 42,
                    "state": "free"
                }
            },
            "neighbor": [
                "lobby_32",
                "kitchen_28"
            ]
        },
        "empty_room_20": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "empty_room_21"
            ]
        },
        "empty_room_21": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_17",
                "empty_room_20",
                "bathroom_5"
            ]
        },
        "empty_room_22": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_15"
            ]
        },
        "empty_room_23": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_16",
                "bathroom_4"
            ]
        },
        "exercise_room_24": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_15"
            ]
        },
        "home_office_25": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_9"
            ]
        },
        "home_office_26": {
            "floor_number": "B",
            "items": {},
            "neighbor": [
                "corridor_17"
            ]
        },
        "kitchen_27": {
            "floor_number": "A",
            "items": {
                "bowl_16": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "eat from",
                        "clean",
                        "hold",
                        "set on"
                    ],
                    "id": 16,
                    "state": "free"
                },
                "chair_22": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 22,
                    "state": "free"
                },
                "chair_23": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 23,
                    "state": "free"
                },
                "oven_1": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "heat",
                        "turn on",
                        "turn off",
                        "clean"
                    ],
                    "id": 1,
                    "state": "free"
                },
                "potted plant_39": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 39,
                    "state": "free"
                },
                "potted plant_49": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 49,
                    "state": "free"
                },
                "sink_3": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 3,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_14",
                "corridor_12",
                "utility_room_36",
                "dining_room_18"
            ]
        },
        "kitchen_28": {
            "floor_number": "A",
            "items": {
                "oven_2": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "heat",
                        "turn on",
                        "turn off",
                        "clean"
                    ],
                    "id": 2,
                    "state": "free"
                },
                "sink_4": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 4,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_10",
                "corridor_11",
                "dining_room_19"
            ]
        },
        "kitchen_29": {
            "floor_number": "B",
            "items": {
                "tv_59": {
                    "accessible": True,
                    "affordance": [
                        "turn on",
                        "turn off",
                        "look at",
                        "move",
                        "plug"
                    ],
                    "id": 59,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_16"
            ]
        },
        "living_room_30": {
            "floor_number": "A",
            "items": {
                "book_13": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 13,
                    "state": "free"
                },
                "bottle_15": {
                    "accessible": True,
                    "affordance": [
                        "grab",
                        "open",
                        "hold",
                        "drink from"
                    ],
                    "id": 15,
                    "state": "free"
                },
                "chair_33": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 33,
                    "state": "free"
                },
                "chair_34": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 34,
                    "state": "free"
                },
                "couch_36": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 36,
                    "state": "free"
                },
                "couch_37": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 37,
                    "state": "free"
                },
                "couch_38": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 38,
                    "state": "free"
                },
                "potted plant_40": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 40,
                    "state": "free"
                },
                "potted plant_51": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 51,
                    "state": "free"
                },
                "potted plant_52": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 52,
                    "state": "free"
                },
                "potted plant_54": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 54,
                    "state": "free"
                },
                "potted plant_55": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 55,
                    "state": "free"
                },
                "vase_17": {
                    "accessible": True,
                    "affordance": [
                        "fill",
                        "pick up",
                        "break",
                        "clean"
                    ],
                    "id": 17,
                    "state": "free"
                }
            },
            "neighbor": [
                "lobby_32",
                "corridor_11"
            ]
        },
        "living_room_31": {
            "floor_number": "A",
            "items": {
                "book_10": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 10,
                    "state": "free"
                },
                "book_11": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 11,
                    "state": "free"
                },
                "book_12": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "read",
                        "borrow",
                        "lend"
                    ],
                    "id": 12,
                    "state": "free"
                },
                "chair_29": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 29,
                    "state": "free"
                },
                "chair_30": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 30,
                    "state": "free"
                },
                "clock_14": {
                    "accessible": True,
                    "affordance": [
                        "look at",
                        "set",
                        "hang",
                        "place"
                    ],
                    "id": 14,
                    "state": "free"
                },
                "couch_35": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "lay on",
                        "step on",
                        "tidy",
                        "clean",
                        "move"
                    ],
                    "id": 35,
                    "state": "free"
                },
                "potted plant_45": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 45,
                    "state": "free"
                },
                "potted plant_46": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 46,
                    "state": "free"
                },
                "potted plant_50": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 50,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_11"
            ]
        },
        "lobby_32": {
            "floor_number": "A",
            "items": {
                "chair_28": {
                    "accessible": True,
                    "affordance": [
                        "sit on",
                        "step on",
                        "clean",
                        "break",
                        "move"
                    ],
                    "id": 28,
                    "state": "free"
                },
                "potted plant_43": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 43,
                    "state": "free"
                }
            },
            "neighbor": [
                "staircase_33",
                "corridor_9",
                "living_room_30",
                "dining_room_19"
            ]
        },
        "staircase_33": {
            "floor_number": "A",
            "items": {
                "potted plant_44": {
                    "accessible": True,
                    "affordance": [
                        "water",
                        "pick up",
                        "move"
                    ],
                    "id": 44,
                    "state": "free"
                }
            },
            "neighbor": [
                "lobby_32",
                "corridor_17"
            ]
        },
        "staircase_34": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_13",
                "corridor_16"
            ]
        },
        "storage_room_35": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_14"
            ]
        },
        "utility_room_36": {
            "floor_number": "A",
            "items": {
                "sink_8": {
                    "accessible": True,
                    "affordance": [
                        "wash",
                        "clean"
                    ],
                    "id": 8,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_13",
                "kitchen_27"
            ]
        }
    }
}


MULESHOE = {
    "agent": {
        "position": "lobby_19",
        "state": "hand-free"
    },
    "name": "muleshoe",
    "rooms": {
        "bathroom_1": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "utility_room_24"
            ]
        },
        "bathroom_2": {
            "floor_number": "A",
            "items": {
                "bottle_65": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "open",
                        "close"
                    ],
                    "id": 65,
                    "state": "free"
                },
                "sink_2": {
                    "accessible": True,
                    "affordance": [
                        "put in",
                        "store"
                    ],
                    "id": 2,
                    "state": "free"
                },
                "toilet_68": {
                    "accessible": True,
                    "affordance": [
                        "set on",
                        "open",
                        "close"
                    ],
                    "id": 68,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_11"
            ]
        },
        "bathroom_3": {
            "floor_number": "A",
            "items": {
                "sink_3": {
                    "accessible": True,
                    "affordance": [
                        "put in",
                        "store"
                    ],
                    "id": 3,
                    "state": "free"
                },
                "toilet_66": {
                    "accessible": True,
                    "affordance": [
                        "set on",
                        "open",
                        "close"
                    ],
                    "id": 66,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_6",
                "closet_10"
            ]
        },
        "bathroom_4": {
            "floor_number": "A",
            "items": {
                "toilet_69": {
                    "accessible": True,
                    "affordance": [
                        "set on",
                        "open",
                        "close"
                    ],
                    "id": 69,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12"
            ]
        },
        "bathroom_5": {
            "floor_number": "A",
            "items": {
                "toilet_67": {
                    "accessible": True,
                    "affordance": [
                        "set on",
                        "open",
                        "close"
                    ],
                    "id": 67,
                    "state": "free"
                }
            },
            "neighbor": [
                "bedroom_8"
            ]
        },
        "bedroom_6": {
            "floor_number": "A",
            "items": {
                "bed_114": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on",
                        "lay on"
                    ],
                    "id": 114,
                    "state": "free"
                },
                "couch_89": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 89,
                    "state": "free"
                },
                "tv_119": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "turn on",
                        "turn off"
                    ],
                    "id": 119,
                    "state": "free"
                }
            },
            "neighbor": [
                "bathroom_3",
                "corridor_12"
            ]
        },
        "bedroom_7": {
            "floor_number": "A",
            "items": {
                "bed_116": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on",
                        "lay on"
                    ],
                    "id": 116,
                    "state": "free"
                },
                "book_16": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 16,
                    "state": "free"
                },
                "book_17": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 17,
                    "state": "free"
                },
                "book_18": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 18,
                    "state": "free"
                },
                "book_19": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 19,
                    "state": "free"
                },
                "chair_85": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 85,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12"
            ]
        },
        "bedroom_8": {
            "floor_number": "A",
            "items": {
                "bed_117": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on",
                        "lay on"
                    ],
                    "id": 117,
                    "state": "free"
                },
                "book_28": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 28,
                    "state": "free"
                },
                "book_29": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 29,
                    "state": "free"
                },
                "book_30": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 30,
                    "state": "free"
                },
                "book_31": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 31,
                    "state": "free"
                },
                "book_32": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 32,
                    "state": "free"
                },
                "bowl_62": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 62,
                    "state": "free"
                },
                "vase_43": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 43,
                    "state": "free"
                },
                "vase_44": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 44,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12",
                "bathroom_5"
            ]
        },
        "bedroom_9": {
            "floor_number": "A",
            "items": {
                "bed_115": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on",
                        "lay on"
                    ],
                    "id": 115,
                    "state": "free"
                },
                "book_10": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 10,
                    "state": "free"
                },
                "book_7": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 7,
                    "state": "free"
                },
                "book_8": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 8,
                    "state": "free"
                },
                "book_9": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 9,
                    "state": "free"
                },
                "bowl_61": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 61,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12"
            ]
        },
        "closet_10": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "bathroom_3"
            ]
        },
        "corridor_11": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "kitchen_16",
                "playroom_20",
                "bathroom_2",
                "lobby_19"
            ]
        },
        "corridor_12": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "bedroom_6",
                "staircase_22",
                "bedroom_9",
                "home_office_15",
                "staircase_21",
                "bedroom_7",
                "bathroom_4",
                "bedroom_8"
            ]
        },
        "dining_room_13": {
            "floor_number": "A",
            "items": {
                "chair_70": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 70,
                    "state": "free"
                },
                "chair_75": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 75,
                    "state": "free"
                },
                "chair_76": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 76,
                    "state": "free"
                }
            },
            "neighbor": [
                "kitchen_16",
                "utility_room_24",
                "living_room_17"
            ]
        },
        "dining_room_14": {
            "floor_number": "A",
            "items": {
                "chair_77": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 77,
                    "state": "free"
                },
                "chair_80": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 80,
                    "state": "free"
                },
                "chair_81": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 81,
                    "state": "free"
                }
            },
            "neighbor": [
                "living_room_18",
                "kitchen_16",
                "lobby_19"
            ]
        },
        "home_office_15": {
            "floor_number": "A",
            "items": {
                "book_24": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 24,
                    "state": "free"
                },
                "book_25": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 25,
                    "state": "free"
                },
                "chair_84": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 84,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12"
            ]
        },
        "kitchen_16": {
            "floor_number": "A",
            "items": {
                "book_12": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 12,
                    "state": "free"
                },
                "book_13": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 13,
                    "state": "free"
                },
                "chair_71": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 71,
                    "state": "free"
                },
                "chair_72": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 72,
                    "state": "free"
                },
                "chair_73": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 73,
                    "state": "free"
                },
                "chair_74": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 74,
                    "state": "free"
                },
                "cup_33": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 33,
                    "state": "free"
                },
                "cup_34": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 34,
                    "state": "free"
                },
                "cup_35": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 35,
                    "state": "free"
                },
                "cup_36": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 36,
                    "state": "free"
                },
                "oven_1": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close",
                        "turn on",
                        "turn off",
                        "cook"
                    ],
                    "id": 1,
                    "state": "free"
                },
                "refrigerator_6": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "put in",
                        "store",
                        "open",
                        "close"
                    ],
                    "id": 6,
                    "state": "free"
                },
                "sink_5": {
                    "accessible": True,
                    "affordance": [
                        "put in",
                        "store"
                    ],
                    "id": 5,
                    "state": "free"
                },
                "vase_41": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 41,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_13",
                "corridor_11",
                "dining_room_14"
            ]
        },
        "living_room_17": {
            "floor_number": "A",
            "items": {
                "book_11": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 11,
                    "state": "free"
                },
                "book_14": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 14,
                    "state": "free"
                },
                "book_15": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 15,
                    "state": "free"
                },
                "book_26": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 26,
                    "state": "free"
                },
                "book_27": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 27,
                    "state": "free"
                },
                "couch_92": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 92,
                    "state": "free"
                },
                "couch_93": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 93,
                    "state": "free"
                },
                "tv_120": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "turn on",
                        "turn off"
                    ],
                    "id": 120,
                    "state": "free"
                },
                "vase_42": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 42,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_13"
            ]
        },
        "living_room_18": {
            "floor_number": "A",
            "items": {
                "book_23": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 23,
                    "state": "free"
                },
                "bowl_59": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 59,
                    "state": "free"
                },
                "bowl_63": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 63,
                    "state": "free"
                },
                "chair_78": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 78,
                    "state": "free"
                },
                "chair_79": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 79,
                    "state": "free"
                },
                "couch_90": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 90,
                    "state": "free"
                },
                "couch_94": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 94,
                    "state": "free"
                },
                "vase_37": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 37,
                    "state": "free"
                },
                "vase_45": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 45,
                    "state": "free"
                },
                "vase_46": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 46,
                    "state": "free"
                },
                "vase_47": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 47,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_14",
                "lobby_19"
            ]
        },
        "lobby_19": {
            "floor_number": "A",
            "items": {
                "vase_38": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 38,
                    "state": "free"
                }
            },
            "neighbor": [
                "living_room_18",
                "staircase_22",
                "corridor_11",
                "dining_room_14"
            ]
        },
        "playroom_20": {
            "floor_number": "A",
            "items": {
                "bench_64": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on"
                    ],
                    "id": 64,
                    "state": "free"
                },
                "chair_82": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 82,
                    "state": "free"
                },
                "chair_83": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 83,
                    "state": "free"
                },
                "chair_86": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 86,
                    "state": "free"
                },
                "chair_87": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 87,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_11"
            ]
        },
        "staircase_21": {
            "floor_number": "A",
            "items": {},
            "neighbor": [
                "corridor_12",
                "television_room_23",
                "utility_room_24"
            ]
        },
        "staircase_22": {
            "floor_number": "A",
            "items": {
                "vase_39": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 39,
                    "state": "free"
                },
                "vase_40": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store"
                    ],
                    "id": 40,
                    "state": "free"
                }
            },
            "neighbor": [
                "corridor_12",
                "lobby_19"
            ]
        },
        "television_room_23": {
            "floor_number": "A",
            "items": {
                "book_20": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 20,
                    "state": "free"
                },
                "book_21": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 21,
                    "state": "free"
                },
                "book_22": {
                    "accessible": True,
                    "affordance": [
                        "open",
                        "close"
                    ],
                    "id": 22,
                    "state": "free"
                },
                "chair_88": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "set on",
                        "sit on"
                    ],
                    "id": 88,
                    "state": "free"
                },
                "couch_91": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 91,
                    "state": "free"
                },
                "couch_95": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 95,
                    "state": "free"
                },
                "couch_96": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "carry",
                        "set on",
                        "sit on"
                    ],
                    "id": 96,
                    "state": "free"
                },
                "tv_121": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "turn on",
                        "turn off"
                    ],
                    "id": 121,
                    "state": "free"
                }
            },
            "neighbor": [
                "staircase_21"
            ]
        },
        "utility_room_24": {
            "floor_number": "A",
            "items": {
                "bowl_60": {
                    "accessible": True,
                    "affordance": [
                        "pick up",
                        "hold",
                        "put in",
                        "store",
                        "set on"
                    ],
                    "id": 60,
                    "state": "free"
                },
                "sink_4": {
                    "accessible": True,
                    "affordance": [
                        "put in",
                        "store"
                    ],
                    "id": 4,
                    "state": "free"
                }
            },
            "neighbor": [
                "dining_room_13",
                "staircase_21",
                "bathroom_1"
            ]
        }
    }
}
def load_scene_graph(scene: str):
    return copy.deepcopy(eval(scene.upper()))


def extract_accessible_items_from_sg(sg: dict):
    accessible_items = []
    for room_name, room_data in sg["rooms"].items():
        if "assets" in room_data:
            assets = room_data.get("assets", {})
            for asset_name, asset_data in assets.items():
                if asset_data.get("accessible", True):
                    accessible_items_asset = []
                    items = asset_data.get("items", {})
                    for item_name, item_data in items.items():
                        if item_data.get("accessible", True):
                            accessible_items_asset.append(item_name)
                    accessible_items.append(
                        {"asset": asset_name, "items": accessible_items_asset})
        else:
            items = room_data.get("items", {})
            for item_name, item_data in items.items():
                if item_data.get("accessible", True):
                    accessible_items.append(item_name)
    return accessible_items


def prune_sg_with_item(sg: dict, item_keep: list):
    pruned_sg = copy.deepcopy(sg)
    for room_name, room_data in pruned_sg["rooms"].items():
        pruned_items = {}
        if "assets" in room_data and any("asset" in elem for elem in item_keep):
            pruned_assets = {}
            assets = room_data.get("assets", {})
            for asset_name, asset_data in assets.items():
                if any(asset_name in elem["asset"] for elem in item_keep):
                    pruned_assets[asset_name] = {}
                    asset_items = asset_data.get("items", {})
                    for item_name, item_data in asset_items.items():
                        if any(item_name in elem["items"] for elem in item_keep):
                            pruned_assets[asset_name][item_name] = item_data
                room_data["assets"] = pruned_assets
        else:
            room_items = room_data.get("items", {})
            for item_name, item_data in room_items.items():
                if item_name in item_keep:
                    pruned_items[item_name] = item_data
            room_data["items"] = pruned_items

    return pruned_sg


def count_rooms(sg: dict):
    return len(sg["rooms"])


def count_items(sg: dict):
    count = 0
    for room_name, room_data in sg["rooms"].items():
        if "assets" in room_data:
            assets = room_data.get("assets", {})
            for asset_name, asset_data in assets.items():
                items = asset_data.get("items", {})
                count += len(items)
        else:
            items = room_data.get("items", {})
            count += len(items)

    return count


def collapsed_sg(sg: dict):
    cg = {}
    cg["name"] = sg["name"]
    cg["rooms"] = {}
    cg["agent"] = sg["agent"]
    for room_name, room_data in sg["rooms"].items():
        cg["rooms"][room_name] = {"items": {},
                                  "neighbor": room_data["neighbor"]}
    return cg


def update_sg(sg: dict, orig_sg: dict, command: str, room: str):
    if command == "expand":
        assert sg["rooms"][room]["items"] == {}, "Room is not empty!"
        sg["rooms"][room]["items"] = orig_sg["rooms"][room]["items"]
    elif command == "contract":
        # assert sg["rooms"][room]["items"] != {}, "Room is empty!"
        sg["rooms"][room]["items"] = {}
    else:
        raise Exception("Invalid command!")
    return sg
