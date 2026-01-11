from googletrans import Translator
f=open("goel.txt","w")

translator=Translator()
english_text="i learn python programming"
translated=translator.translate(english_text,src='en',dest='hi')
pu=str(translated)
f.write(pu)
f.close()