#We are going to creafte a list of quotes
#ask for a quote
#iterate through the list, search for it
#if not found, i was wrong
#capitailzation should be irelevant
#later i will sort by domain

Macbeth_Quotes = ["fair is foul, and foul is fair","is this a dagger which I see before me","unsex me here","out, damned spot! out, i say!","Double, double toil and trouble: Fire burn, and cauldron bubble.","Stars, hide your fires; Let not light see my black and deep desires.","Will all great Neptune’s ocean wash this blood Clean from my hand?","Life’s but a walking shadow... Signifying nothing.","Look like the innocent flower, But be the serpent under’t.","All the perfumes of Arabia will not sweeten this little hand.","If you can look into the seeds of time, And say which grain will grow and which will not.","There’s daggers in men’s smiles.","Macbeth shall never vanquished be until Great Birnam wood to high Dunsinane Hill Shall come against him.","Macduff was from his mother's womb Untimely ripped","Lay on, Macduff, And damned be him that first cries, 'Hold, enough!'"]

Completed_Quotes = []

def Compress(string):
	#Compresses string. No spaces. No punctuation
	newstring = string
	newstring = newstring.replace(" ","")
	newstring = newstring.replace(",","")
	newstring = newstring.replace("!","")
	newstring = newstring.replace(".","")
	newstring = newstring.replace("?","")
	newstring = newstring.replace("'","")
	return newstring;

print("Hello. Thank you for joining us. You are going to name as many macbeth quotes as you can. Please notify me at onathan481@gmail.com (Or if you know me personally, just.. tell me) if you believe there is a quote missing. I hope this helps you pass yoyr GCSEs. I have tried to be kind to you so you do not have to get the quotes exactly. Capitalization is not required. Punctuation is not required. However there may be disputes as to where a quote should end. Type \"stop\" to stop. And with that, I believe we can begin. ")
No_Right = 0
while True:
	
	Quote = input("Give me a quote. ").lower()
	
	Is_Right = False
	Is_Copied = False
	
	if Quote == "stop":
		break;
	
	for item in Completed_Quotes:
		if Compress(str(item)) == Compress(Quote):
			Is_Copied = True
	
	for item in Macbeth_Quotes:
		if Compress(str(item)) == Compress(Quote):
			#Compares quotes
			if Is_Copied == False:
				No_Right += 1
			Is_Right = True
			Completed_Quotes.append(item)
			break;
	if Is_Right == False:
		print("Oops, thats not a quote, or at least one that I know.")
	elif Is_Copied == True:
		print("Oops. You've already gave us that one. ")
	else:
		print("Nice.")

#Checks how many correct quotes and respomds accordingly.
if No_Right == 0:
	print("You got... no quotes.")
if No_Right == 1:
	print("You got one singular quote.")
if No_Right > 1 and No_Right < 6:
	print("You got", str(No_Right), "quotes. Not bad.")
if No_Right > 5 and No_Right < 10:
	print("You got", str(No_Right), "quotes. Your on your way.")
if No_Right > 10 and No_Right < 25:
	print("You got", str(No_Right), "quotes! You are well on your way.")
if No_Right > 25 and No_Right < 50:
	print("You got", str(No_Right), "quotes! Great job! Keep it up smarty pants!")
if No_Right > 50 and No_Right < 100:
	print("You got", str(No_Right), "quotes. Woah. Do you think shakespear knows that many quotes?")
if No_Right > 100:
	print(str(No_Right), "correct. I fear you.")