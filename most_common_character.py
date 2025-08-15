def most_common_character(string):
  count = 0
  prev_count = 0
  max_char = string[0]
  for item in string:
    count = string.count(item)
    if count > prev_count:
      max_char = item
      prev_count = count
  return max_char

if __name__ == "__main__":
  first_string = "abcdbde"
  print(most_common_character(first_string))

  second_string = "exemplaryelementary"
  print(most_common_character(second_string))
