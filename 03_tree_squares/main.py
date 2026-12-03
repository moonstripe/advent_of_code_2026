import math
from typing import final

one_slug = "example_one_square.txt"
two_slug = "example_two_squares.txt"
five_slug = "example_five_squares.txt"
thirty_slug = "example_thirty_squares.txt"
input_slug = "input.txt"

def filename_constructor(slug: str) -> str:
    return f"03_tree_squares/{slug}"

def get_tree_coordinates(tree_map_file: str) -> list[tuple[int, int]]:
    coordinates: list[tuple[int, int]] = []

    with open(tree_map_file, "r", encoding="utf-8") as file:
        content = file.read()
        rows = content.split("\n")
        for idx, row in enumerate(rows):
            # early return for empty row (last row)
            if row == "":
                return coordinates

            for jdx, column in enumerate(list(row)):
                if column == "#":
                    coordinates.append((jdx, idx))
        
    # should not run:
    return coordinates

def dimension_check(coordinate_list: list[tuple[int, int]]) -> tuple[int, int]:
    # helper check to find max rows and max columns form the coordinate list
    xs = [x for (x, _) in coordinate_list]
    ys = [y for (_, y) in coordinate_list]

    return max(xs), max(ys)

def check_if_coordinate_can_into_square_naive(coordinate: tuple[int, int], coordinate_list: list[tuple[int,int]], max_dimensions: tuple[int, int]) -> int:
    # coordinates
    x1, y1 = coordinate
    
    in_same_row = [[x2, y2] for x2, y2 in coordinate_list if y2 == y1 and x2 > x1 ]

    valid_distances_x = []

    for [x, _] in in_same_row:
        distance = x-x1
        if (x1 + distance <= max_dimensions[0]):
            valid_distances_x.append(x-x1)
    
    valid_squares = 0
        
    for valid_distance in valid_distances_x:
        top_right: tuple[int,int] = (x1+valid_distance, y1)
        bottom_left: tuple[int, int] = (x1, y1 +valid_distance)
        bottom_right: tuple[int, int] = (x1 + valid_distance, y1 + valid_distance)

        if top_right in coordinate_list and bottom_left in coordinate_list and bottom_right in coordinate_list:
            print("square coordinates:")
            print(f"{coordinate}, {top_right}")
            print(f"{bottom_left}, {bottom_right}")


            valid_squares += 1


    return valid_squares



def get_squares_from_slug_naive(slug: str) -> int:
    coordinates = get_tree_coordinates(tree_map_file=filename_constructor(slug=slug))

    total_squares = 0
    for coordinate in coordinates:
        valid_squares = check_if_coordinate_can_into_square_naive(coordinate=coordinate, coordinate_list=coordinates, max_dimensions=dimension_check(coordinate_list=coordinates))

        total_squares += valid_squares

    return total_squares

assert(get_squares_from_slug_naive(one_slug) == 1)
assert(get_squares_from_slug_naive(two_slug) == 2)
assert(get_squares_from_slug_naive(five_slug) == 5)
assert(get_squares_from_slug_naive(thirty_slug) == 30)

# print(get_squares_from_slug_naive(input_slug))

#puzzle 2 oh god oh fuck the squares can be rotated.
one_rotated = "example_one_rotated.txt"
six_rotated = "example_six_rotated.txt"
five_rotated = "example_five_rotated.txt"

def check_if_coordinate_can_into_square_rotated(coordinate: tuple[int, int], coordinate_list: list[tuple[int,int]], max_dimensions: tuple[int, int]) -> list[list[tuple[int, int]]]:

    
    squares = []

    # coordinates
    x1, y1 = coordinate
    
    # instead of relying on 180 deg distance, we need to store vector information between this point and all other points 
    angle_vectors_from_coordinate = []
    for (x2, y2) in coordinate_list:
        if x2 != x1 or y2 != y1:
            angle_vectors_from_coordinate.append((x2-x1, y2-y1))

    # if there are two 90 degree angles
    perpendicular_vectors = []
    for angle_vector in angle_vectors_from_coordinate:
        xa, ya = angle_vector
        clockwise_vector = (ya, xa * -1)
        if (ya, xa * -1) in angle_vectors_from_coordinate:
            perpendicular_vectors.append(angle_vector)
            perpendicular_vectors.append(clockwise_vector)
    
    if len(perpendicular_vectors) < 2:
        return squares

    
    for i in range(0, len(perpendicular_vectors), 2):
        
        point1 = (x1 + perpendicular_vectors[i][0], y1 + perpendicular_vectors[i][1])
        point2 = (x1 + perpendicular_vectors[i+1][0], y1 + perpendicular_vectors[i+1][1])

        final_point = (point1[0] + perpendicular_vectors[i][1], point1[1] + perpendicular_vectors[i][0] * -1)

        if final_point in coordinate_list:
            squares.append([coordinate, point1, point2, final_point])
    print(squares) 
    return squares


def get_squares_from_slug_rotated(slug: str) -> int:
    coordinates = get_tree_coordinates(
        tree_map_file=filename_constructor(slug=slug)
    )

    total_squares = []

    for coordinate in coordinates:
        valid_squares = check_if_coordinate_can_into_square_rotated(
            coordinate=coordinate,
            coordinate_list=coordinates,
            max_dimensions=dimension_check(coordinate_list=coordinates)
        )
        total_squares.extend(valid_squares)

    # Deduplicate across all coordinates
    unique_squares = list({
        frozenset(square)
        for square in total_squares
    })


    return len(unique_squares)

assert(get_squares_from_slug_rotated(one_rotated) == 1)
assert(get_squares_from_slug_rotated(six_rotated) == 6)
assert(get_squares_from_slug_rotated(five_rotated) == 5)

print(get_squares_from_slug_rotated(input_slug))
