## Xavier Nazario
## COP 1000


# Get score one
# Get score two
# Get score three
# Calculate the average of the three scores by adding the three scores
# and dividing the sum by 3
# Display average in percentage to 2 decimal places


def main():

# Get three scores and assign to variables score_one,
# score_two, and score_three
    score_one = float(input('Enter score from test 1: '))
    score_two = float(input('Enter score from test 2: '))
    score_three = float(input('Enter score from test 3: '))

#Calculate average of the scores and assigning average variable
    average = (score_one + score_two + score_three) / 3.0

#Display average of scores
    print(f'The average of these scores is {average:.2f}%')

main()
