# Math to Code

The five Python functions are in "math_functions.py". Run the tests with:


All 11 test cases passed. Each `assert` compares the result from the function with an expected value.

## 1-1 Vector length

I square `x` and `y`, add them and take the square root. With 3 and 4, the result is the square root of 25, which is 5.

In Snake, this could measure the distance from the head to the apple using the difference between their positions.

## 1-2 Absolute value

I use an `if` to flip the sign when `x` is negative. For example, −7 becomes 7 and 4 stays 4.

In Pong, this could tell the computer paddle how far it is from the ball vertically.

## 1-3 Sum of squares

I use a loop to add the squares from 0 to `n`. I write `range(0, n + 1)` to include `n`, then divide the total by `n`. For `n = 2`, the result is `(0 + 1 + 4) / 2 = 2.5`.

If upgrades cost 1, 4, 9 and so on, this gives the average price of the first `n` upgrades.

## 1-4 Sum and product

For each `i`, the inner loop multiplies the factors `i * j` where `j` is different from `i`. I reset the product to 1 for each new `i` because multiplying by 1 keeps the first factor unchanged. The outer loop adds `3 * i + n * product` to the total. For `n = 2`, both products are 2, so the two terms are 7 and 10. The result is 17.

In an RPG, the inner loop could apply bonuses from the other party members to each character.

## 1-5 Sine, cosine and square root

I calculate the three terms separately and add them. Python uses radians for the angle. At 0 radians with `x = 1` and `y = 3`, the terms are −2, 0 and 2, so the result is 0. The tests round the result to six decimal places to allow for small rounding errors.

Sine and cosine could give the X and Y offsets of a shield orbiting the player.
