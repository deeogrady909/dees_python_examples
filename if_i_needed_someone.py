def extract_love_sentences(filename):
  """Extracts sentences containing the word "love" from a given file.

  Args:
    filename: The name of the file to read.

  Returns:
    A list of sentences containing the word "love".
  """

  love_sentences = []
  with open(filename, 'r') as f:
    for line in f:
      if "love" in line.lower():
        love_sentences.append(line.strip())

  return love_sentences

if __name__ == "__main__":
  filename = "if_i_needed_someone.txt"  # Replace with your file name
  love_sentences = extract_love_sentences(filename)

  for sentence in love_sentences:
    print(sentence)
