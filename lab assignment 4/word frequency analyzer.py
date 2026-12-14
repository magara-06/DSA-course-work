
"""
 
 Project 5: Word Frequency Analyzer
Write a program that reads a paragraph and determines:
1.
 Number of words.
2.
 Number of unique words.
3.
 Frequency of each word.
4.
 Most frequently occurring word.
5.
 Least frequently occurring word.
6.
 Words occurring more than five times.
7.
 Whether a particular word occurs in the text.

"""

#program for word frequecn analyzer
class wordAnalyzer:
    def __init__(self, text):
        self.text = text #this is the input text to be analyzed
        self.word_count = {} #this is where the word frequency will be stored
    
    #function to analyze the text and count the frequency of each word
    def analyze(self):
        words = self.text.split() #split each word into a list
        
        for word in words:
            word = word.lower().strip('.,!?";:') #convert to lowercase and remove punctuation
            
            if word in self.word_count:
                self.word_count[word] += 1
            else:
                self.word_count[word] = 1

        return self.word_count
    
    #function to get the number of words in the text
    def get_word_count(self):
        return len(self.text.split())

    #function to get the number of unique words in the text
    def get_unique_word_count(self):
        return len(self.word_count)

    #function to get the frequency of a specific word
    def get_word_frequency(self, word):
        return self.word_count.get(word, 0)

    #function to get the most frequently occurring word
    def get_most_frequent_word(self):
        if not self.word_count:
            return None
        return max(self.word_count, key=self.word_count.get)

    #function to get the least frequently occurring word
    def get_least_frequent_word(self):
        if not self.word_count:
            return None
        return min(self.word_count, key=self.word_count.get)



myword = wordAnalyzer("This is a sample text. This text is for testing the word frequency analyzer. The word frequency analyzer will count the frequency of each word in this text.")
print(myword.analyze())
print("Total number of words:", myword.get_word_count())
print("Total number of unique words:", myword.get_unique_word_count())
print(myword.get_word_frequency("is"))
print(f"The least occurring letter is '{myword.get_least_frequent_word()}'")
print(f"The most occurring word in the sentence is : '{myword.get_most_frequent_word()}'" )