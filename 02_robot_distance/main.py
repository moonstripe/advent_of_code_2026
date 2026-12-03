WAYPOINT_ORDER = list("roygbv")
INPUT = list("rygvvyyroyyoyggoyrryyyooorrrorovyryyvvvggygyryggyygvyggovogyoyrrrvgyyyogyvyyggvgrgryoygryorrroooyryogovyyyvgvoyoyrryyggrrvggyrogyvrgyoygvovvovvoyvrgrogoogrygvrgooyyrggvgyvvyoyggogogoyovroovovyrvrooyrgoggooyoyrrryygooyyoygrygvygvrooyvooogoyyyrogrrryvvoroyygyyygrryggryyrrroyogovoooyvyyooyyoooovvvyvoyryrrgyogorooooyryovygvvvorogrogogoyggvyvyyvovoggyoorvrvgoggoyrgygvggvrvygvyyvggvoogvrggrgyyroogooyoorgrovrggooggryovyyrorrvryrygorrgrrryooovorovvyryvyoooggovrggogoooyygvoyrgygygyrorogyovryoovroogogrrgryrogyvgryyyoyyyggggogrygvygvgryroovgogroovgrogyvyryggvvgrvrrgvryryrvgygyyoyooyvvygyvyrgvgyggoooovrroyvyoovyyggoggovovgooyrogoyorvyogygorgroyvoyoyygyryrrgyrygyogyyggorgoooorrorvrggyoogyvovogovygyygvorggyggrrgyyvvovgrryoggyggrogoyvgvyyrrgvgovryogyryyyyyyrvyvyvyygygyroovoyyrroryrvvvryrygogyovroyvgyrrryvgvogvyvgrooyrryyygyyyyygvvyygovororgvgvoorgyyggoyyvgyrvrvgyyrvgyoygvvrgygoygryorgyvoygyyrrvyyoygyryogogggvvogvgygrygogovrvvogvrrygooggvroygyoyoryygorvovgrrygvgyoyovggoogyrryrgvvyrvgoyyovoyoyrooyoyyyyovyrgyorvgovyygyyoooyovvyoyoorroryrygyooryyyvrovooyrr")

# puzzle 1
# Take the current letter, and the next letter, and determine the distance
def distance_to_next(current_letter: str, next_letter: str) -> int:
    current_letter_idx = WAYPOINT_ORDER.index(current_letter)
    next_letter_idx = WAYPOINT_ORDER.index(next_letter)
    distance = 0
    # full loop case
    if current_letter_idx == next_letter_idx:
        distance += 6
        return distance

    # not a full loop but might require loop around
    if next_letter_idx < current_letter_idx:
        distance = next_letter_idx - current_letter_idx + 6
        return distance 

    # not a full loop, doesn't require loop around
    distance = next_letter_idx - current_letter_idx
    return distance

def naive_distance(start_letter: str = "r", input: list[str] = INPUT):
    total_distance = distance_to_next(start_letter, input[0])
    for idx, value in enumerate(input):
      # exit early if there is no "next letter"
      if idx == len(input) - 1:
        return total_distance
      # calculation
      distance_to_next_letter = distance_to_next(value, input[idx + 1])
      total_distance += distance_to_next_letter

print(f"puzzle #1: {naive_distance("r")}")

# puzzle 2 
# using the same instructions in INPUT, maximize the distance by reorganizing the instructions


def maximize_distance(start_letter: str = "r"):
    new_input = []
    current_index = WAYPOINT_ORDER.index(start_letter)
    
    while abs(current_index) + 1 != len(WAYPOINT_ORDER) + 1:
        for i in INPUT:
            if i == WAYPOINT_ORDER[current_index]:
              new_input.append(i)

        current_index -= 1
    return new_input

update = maximize_distance(start_letter="r")
optimized_d = naive_distance(start_letter="r", input=update)

print(optimized_d)


    


