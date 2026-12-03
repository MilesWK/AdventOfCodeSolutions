puzzle_input = "byvryoororyvbvrryrroyoovrrvvorroybryrvorbobyooyyrorvyvvovoboroyoyoyovobovorvyrorbovryvvoryrvyoorvroooyyvyyyrvobbovoyorrroobryovoborvrvyrororbvoryrvyyrrrbborovryvovbyoyryoyyyrobbovrbbyrrvovrooorvoooorovboorbrvbroorvyrbbyoyyyrrbvyyyryvyrovrbrbryrobbvbroovovvyoyyryyvbryvybororooryooyorrrorvyovooyyyryvobrrvyrvvoovoyvobobyvvybryrooryorbvryborbvbooorrrbyobovrroyoovroborrvbyyybbrobbrrvroovvoovororrbbbyoyyobobyryrbryryorvbvorvrvoybrryoorrryrvoooyyoyvrobroyoyvbyyryoryvobyobbyobvvybrrbrvvvorvyrrbyvoorbyyoroorvbyovooorrryborryboorbybybyrbobrorroyrryooyooyborrbbobooroyboroybvrorororrvrrrbooooyobryyvvoroovyboyrrbyyoyvyooborovrrvboobovryovovbrvororoobobbryorrybboborryyoryryrvrryoyobryrybbrobryryrrovyyryvvoorboroyrroyboovovorryrybboybooyboobboyrrrrooyrorvyrrvyrvvoooovrvrrbrobbryoyrrrvvorryorrrrvorbyyoobrrvrboobvoyoyrbooryrbvbrobvoyyyovyoorvvvyovroobryorvbborvyoyrryyorrvoboyooyobvbryorryrvbyororryrvyyobvrroroorroovryryvbyvroyyyvoyoyryoryoyrbrvryyvboyyorvrrovorryovbryoobboyryrrbvrbybbbooobbvobbrvyyovry"
key = ["r", "o", "y", "g", "b", "v"]
rs = []
os = []
ys = []
gs = []
bs = []
vs = []

for char in puzzle_input:
    if char == "r":
        rs.append("r")
    if char == "o":
            os.append("o")
    if char == "y":
            ys.append("y")
    if char == "g":
            gs.append("g")
    if char == "b":
            bs.append("b")
    if char == "v":
            vs.append("v")

sorted_list = rs + vs + bs + gs + ys + os
print(sorted_list)
master = {
    "r": {
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
        "r": 6,
    },
    "o": {
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4,
        "r": 5,
        "o": 6,
    },
    "y": {
        "g": 1,
        "b": 2,
        "v": 3,
        "r": 4,
        "o": 5,
        "y": 6,
    },
    "g": {
        "b": 1,
        "v": 2,
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6,
    },
    "b": {
        "v": 1,
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6,
    },
    "v": {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    },
}

##########
# PART 1 #
##########

current_letter = "r"
master_distance = 0
for char in puzzle_input:
    master_distance += master[current_letter][char]
    current_letter = char
print(f"PART 1 ANSWER: {master_distance}")

##########
# PART 2 #
##########

current_letter = "r"
master_distance = 0
print("PART 2:")
for item in sorted_list:
    master_distance += master[current_letter][item]
    current_letter = char
print(f"PART 2 ANSWER: {master_distance}")