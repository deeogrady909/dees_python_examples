def extract_unique_love_sentences(filename):
  """Extracts unique sentences containing the word "love" from a given file.

  Args:
    filename: The name of the file to read.

  Returns:
    A list of unique sentences containing the word "love".
  """

  love_sentences = set()
  with open(filename, 'r') as f:
    for line in f:
      if "love" in line.lower():
        love_sentences.add(line.strip())

  return list(love_sentences)

if __name__ == "__main__":
  filename = "if_i_needed_someone.txt"  # Replace with your file name
  unique_love_sentences = extract_unique_love_sentences(filename)

#  for sentence in unique_love_sentences:
#    print(sentence)
  print(unique_love_sentences)
