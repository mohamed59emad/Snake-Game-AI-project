def CreateGrid(rows, cols):
    grid = []

    for i in range(rows):
        row = []

        for j in range(cols):
            row.append(0)

        grid.append(row)

    return grid

grid = CreateGrid(5, 5)
for row in grid:
    print(row)


def initialization_Snake():
    snake = [
        (2 , 2),
        (2 , 1),
        (2 , 0)
    ]
    return snake

snake = initialization_Snake()
print(snake)
print('head : ' , snake[0])
print('snake_length : ', len(snake))


import random
def food_generator(rows, cols, snake):
    founded_positions = []
    for i in range(rows):
        for j in range(cols):
            if(i,j) not in  snake:
                founded_positions.append((i, j))

    if len(founded_positions) == 0:
        return None
    return random.choice(founded_positions)

def snake_moving(snake, direction, food):
    head_row, head_col = snake[0]

    if direction == 'up':
        new_head = (head_row - 1, head_col)
    elif direction == 'down':
        new_head = (head_row + 1, head_col)
    elif direction == 'right':
        new_head = (head_row , head_col+1)
    elif direction == 'left':
        new_head = (head_row, head_col-1)
    else:
        raise ValueError("Invalid direction")

    snake.insert(0, new_head)
    if new_head == food:
        pass
    else:
        snake.pop()
    return snake

def collisin_check(rows, cols, snake):
    head_row, head_col = snake[0]
    if (head_row < 0 or head_row >= rows or head_col < 0 or head_col >= cols):
        return True
    if snake[0] in snake[1:]:
        return True
    return False

def get_game_state(rows, cols, snake, food):
    game_state = {

        'rows': rows,
        'cols': cols,
        'snake': snake,
        'food': food
    }
    return game_state


def update_game_state(rows, cols, snake, food, direction):
    snake = snake_moving(snake, direction, food)
    if collisin_check(rows, cols, snake):
        return snake, food, True
    if snake[0] == food:
        food = food_generator(rows, cols, snake)
    game_over = False
    if food is None:
        game_over = True

    return snake, food, game_over


def reset_game(rows, cols):
    grid = CreateGrid(rows, cols)
    snake = initialization_Snake()
    food = food_generator(rows, cols, snake)

    for i , j in snake:
        grid[i][j] = 1

    if food is not None:
        food_row, food_col = food
        grid[food_row][food_col] = 2

    game_state = {
        "grid": grid,
        "snake": snake,
        "food": food,
        "rows": rows,
        "cols": cols,
        "game_over": food is None
    }

    return game_state

state = reset_game(20, 20)

test_snake = state["snake"].copy()

moved_snake = snake_moving(
    test_snake,
    "up",
    state["food"]
)

print("New Snake:", moved_snake)
print("New Head:", moved_snake[0])
print("New Length:", len(moved_snake))