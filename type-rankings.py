import math
import numpy as np

type_offensive_effectiveness = {
  #            NOR FIR WAT ELE GRA ICE FIG POI GRO FLY PSY BUG ROC GHO DRA DAR STE FAI
  "normal":   [1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1/2,0  ,1  ,1  ,1/2,1  ],
  "fire":     [1  ,1/2,1/2,1  ,2  ,2  ,1  ,1  ,1  ,1  ,1  ,2  ,1/2,1  ,1/2,1  ,2  ,1  ],
  "water":    [1  ,2  ,1/2,1  ,1/2,1  ,1  ,1  ,2  ,1  ,1  ,1  ,2  ,1  ,1/2,1  ,1  ,1  ],
  "electric": [1  ,1  ,2  ,1/2,1/2,1  ,1  ,1  ,0  ,2  ,1  ,1  ,1  ,1  ,1/2,1  ,1  ,1  ],
  "grass":    [1  ,1/2,2  ,1  ,1/2,1  ,1  ,1/2,2  ,1/2,1  ,1/2,2  ,1  ,1/2,1  ,1/2,1  ],
  "ice":      [1  ,1/2,1/2,1  ,2  ,1/2,1  ,1  ,2  ,2  ,1  ,1  ,1  ,1  ,2  ,1  ,1/2,1  ],
  "fighting": [2  ,1  ,1  ,1  ,1  ,2  ,1  ,1/2,1  ,1/2,1/2,1/2,2  ,0  ,1  ,2  ,2  ,1/2],
  "poison":   [1  ,1  ,1  ,1  ,2  ,1  ,1  ,1/2,1/2,1  ,1  ,1  ,1/2,1/2,1  ,1  ,0  ,2  ],
  "ground":   [1  ,2  ,1  ,2  ,1/2,1  ,1  ,2  ,1  ,0  ,1  ,1/2,2  ,1  ,1  ,1  ,2  ,1  ],
  "flying":   [1  ,1  ,1  ,1/2,2  ,1  ,2  ,1  ,1  ,1  ,1  ,2  ,1/2,1  ,1  ,1  ,1/2,1  ],
  "psychic":  [1  ,1  ,1  ,1  ,1  ,1  ,2  ,2  ,1  ,1  ,1/2,1  ,1  ,1  ,1  ,0  ,1/2,1  ],
  "bug":      [1  ,1/2,1  ,1  ,2  ,1  ,1/2,1/2,1  ,1/2,2  ,1  ,1  ,1/2,1  ,2  ,1/2,1/2],
  "rock":     [1  ,2  ,1  ,1  ,1  ,2  ,1/2,1  ,1/2,2  ,1  ,2  ,1  ,1  ,1  ,1  ,1/2,1  ],
  "ghost":    [0  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,2  ,1  ,1  ,2  ,1  ,1/2,1  ,1  ],
  "dragon":   [1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,1  ,2  ,1  ,1/2,0  ],
  "dark":     [1  ,1  ,1  ,1  ,1  ,1  ,1/2,1  ,1  ,1  ,2  ,1  ,1  ,2  ,1  ,1/2,1  ,1/2],
  "steel":    [1  ,1/2,1/2,1/2,1  ,2  ,1  ,1  ,1  ,1  ,1  ,1  ,2  ,1  ,1  ,1  ,1/2,2  ],
  "fairy":    [1  ,1/2,1  ,1  ,1  ,1  ,2  ,1/2,1  ,1  ,1  ,1  ,1  ,1  ,2  ,2  ,1/2,1  ]
}

type_number = {
    0: "normal",
    1: "fire",
    2: "water", 
    3: "electric",
    4: "grass",
    5: "ice",
    6: "fighting", 
    7: "poison",
    8: "ground",
    9: "flying",
    10: "psychic",
    11: "bug",
    12: "rock",
    13: "ghost",
    14: "dragon",
    15: "dark",
    16: "steel",
    17: "fairy"
}
types = list(type_offensive_effectiveness.keys())
# generate list of mono types
monotypes_list = list(type_offensive_effectiveness.keys())
# generate list of dual types
dualtypes_list = []
for x in range(len(types) - 1):
    for y in range(x + 1, len(types)):
        dualtypes_list.append(types[x] + "/" + types[y])
types.extend(dualtypes_list)
# calculate type offensive scores
type_offensive_scores = dict.fromkeys(types, 0)
for type in types:
    if type.find('/') == -1:
        score = 0
        for x in range(len(monotypes_list)):
            for y in range(x, len(monotypes_list)):
                modifier = 1
                if x == y:
                    modifier = type_offensive_effectiveness[type][x]
                else:
                    modifier = type_offensive_effectiveness[type][x] * type_offensive_effectiveness[type][y]
                if modifier == 0:
                    score -= 3
                else:
                    score += math.log2(modifier)
        type_offensive_scores[type] = score
    else:
        score = 0
        dual_type = type.split("/")
        primary_type = dual_type[0]
        secondary_type = dual_type[1]
        for x in range(len(monotypes_list)):
            for y in range(x, len(monotypes_list)):
                primary_modifier = 1
                secondary_modifier = 1
                if x == y:
                    primary_modifier = type_offensive_effectiveness[primary_type][x]
                    secondary_modifier = type_offensive_effectiveness[secondary_type][x]
                else:
                    primary_modifier = type_offensive_effectiveness[primary_type][x] * type_offensive_effectiveness[primary_type][y]
                    secondary_modifier = type_offensive_effectiveness[secondary_type][x] * type_offensive_effectiveness[secondary_type][y]
                primary_score = 0
                secondary_score = 0
                if primary_modifier == 0:
                    primary_score = -3
                else:
                    primary_score = math.log2(primary_modifier)
                if secondary_modifier == 0:
                    secondary_score = -3
                else:
                    secondary_score = math.log2(secondary_modifier)
                final_type_score = max(primary_score, secondary_score)
                score += final_type_score
                # debug_type = 'ground/fairy'
                # if type == debug_type:
                #     print(debug_type + ' against ' + (monotypes_list[x] if x == y else monotypes_list[x] + '/' + monotypes_list[y]) + ' is ' + str(final_type_score))
                #     print()
                # if type == debug_type and x == len(monotypes_list) - 1:
                #     print(debug_type + ' total score is ' + str(score))
        type_offensive_scores[type] = score
type_offensive_scores = dict(sorted(type_offensive_scores.items(), key=lambda x:x[1], reverse=True))

# calculate pokemon defensive effectiveness
type_matrix = []
for type in monotypes_list:
    type_matrix.append(type_offensive_effectiveness[type])
type_matrix = np.array(type_matrix)
type_defensive_matrix = np.transpose(type_matrix)
type_defensive_effectiveness = {}
for x in range(len(type_defensive_matrix)):
    type_defensive_effectiveness[type_number[x]] = type_defensive_matrix[x].tolist()
# for each type, calculate score, which would be the opposite scoring of the offensive matrix (turn negative into positive after doing the log)
type_defensive_scores = dict.fromkeys(types, 0)
for type in types:
    if type.find('/') == -1:
        score = 0
        for x in range(len(monotypes_list)):
            modifier = type_defensive_effectiveness[type][x]
            if modifier == 0:
                score += 3
            else:
                score -= math.log2(modifier)
        type_defensive_scores[type] = score
    else:
        score = 0
        dual_type = type.split("/")
        [primary_type, secondary_type] = dual_type
        for x in range(len(monotypes_list)):
            primary_modifier = type_defensive_effectiveness[primary_type][x]
            secondary_modifier = type_defensive_effectiveness[secondary_type][x]
            modifier = primary_modifier * secondary_modifier
            if modifier == 0:
                score += 3
            else:
                score -= math.log2(modifier)
            # debug_type = 'ground/steel'
            # if type == debug_type:
            #     print(monotypes_list[x] + ' against ' + debug_type + ' is ' + str(modifier))
            # if type == debug_type and x == len(monotypes_list) - 1:
            #     print(debug_type + ' total score is ' + str(score))
        type_defensive_scores[type] = score
type_defensive_scores = dict(sorted(type_defensive_scores.items(), key=lambda x:x[1], reverse=True))
offense_max = list(type_offensive_scores.items())[0][1]
offense_min = list(type_offensive_scores.items())[-1][1]
defense_max = list(type_defensive_scores.items())[0][1]
defense_min = list(type_defensive_scores.items())[-1][1]
offense_range = offense_max - offense_min
defense_range = defense_max - defense_min
for key, value in type_offensive_scores.items():
    type_offensive_scores[key] = (value - offense_min) / offense_range
for key, value in type_defensive_scores.items():
    type_defensive_scores[key] = (value - defense_min) / defense_range
print("Types ranked offensively from worst to best: ")
print()
for key, value in type_offensive_scores.items():
    print(key + ": " + str(value))
print()
print("Types ranked defensively from worst to best: ")
print()
for key, value in type_defensive_scores.items():
    print(key + ": " + str(value))

overall_scores = {}
for type in types:
    overall_scores[type] = (type_offensive_scores[type] + type_defensive_scores[type]) / 2
print()
print("Types ranked overall from worst to best: ")
print()
overall_scores = dict(sorted(overall_scores.items(), key=lambda x:x[1]))
for key, value in overall_scores.items():
    print(key + ": " + str(value))