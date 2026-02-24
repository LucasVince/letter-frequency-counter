def letter_frequency_counter (word): 
  word = word.replace(" ", "").lower() 
  non_repeat_letters = "" 
  frenquency_object = {} 
  
  for c in range(len(word)): 
    if word[c] in non_repeat_letters: 
      continue 
      
    non_repeat_letters += word[c]
    frenquency_object[word[c]] = word.count(word[c])
    
  frenquency_object["most frequnt letter"] = max(frenquency_object, key=frenquency_object.get)
  
  return frenquency_object
