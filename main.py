elf.word = word
self.meaning  = meaning
def__str__(self):
#we will return a string 
return (self.word+self.meaning+'')
flash =
print ("welcome to flashcard application")
#the following loop will be repeted until 
#user stops to add the falshcard
while (true)
word =  input("enter the name you want to add to flashcard:")
meaning = input("enter the meaning of the word:")
flash.apprend(word,meaning)
if(caption):
    break
