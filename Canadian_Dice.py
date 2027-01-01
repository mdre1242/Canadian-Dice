import random
import math
import itertools
from itertools import *

def roll(number):#this function requires an input of a number which is how many dice are rolled(1-5)
  roll=[]
  for i in range(0,number):
    roll.append(random.randint(1, 6)) #rolls number ammount of times and adds it to the list roll.
  return roll

def face_count_vector(input):
  #**print("the roll is",input)
  face_c_vector=[0,0,0,0,0,0]
  for i in range(0,len(input)):
    #if input[i]==0:
      #break
    face_c_vector[input[i]-1]+=1 #this takes the dices value, and then assigns it to the i-1 slot since lists start at 0.
    #example: input[1]=6, we need to put this in the 5th slot
  #**print(face_c_vector)
  return face_c_vector

def probability(fc_vector):
  fcv_factorial=1
  for count in fc_vector:
    fcv_factorial*=math.factorial(count)
  n=sum(fc_vector)#Counts the total number of dice rolled
  weight =math.factorial(n)//fcv_factorial

  chance=100*weight/(6**n)
  #**print("weight is",weight)
  #**print("chance is",chance,"percent")
  return weight

def scoring (facecount_vector):
  score=0
  if (facecount_vector[0:5]==[1,1,1,1,1]): #checks if facecount_vector from indices 0 to 5(5 numbers)
    score = 2000
    return score
  elif(facecount_vector[1:6]==[1,1,1,1,1]):#checks if facecount_vector from indices 1 to 6(5 numbers)
    score = 2500
    return score
  for i in [1,2,3,5]:
    if facecount_vector[i]>=3:
      score =(i+1)*100*2**(facecount_vector[i]-3)
  for i in [0,4]:
    if facecount_vector[i]>=3 and i==4:
      score =(i+1)*100*2**(facecount_vector[i]-3)
    elif(facecount_vector[i]>=3 and i==0):
      score=(i+1)*1000*2**(facecount_vector[i]-3)
  if facecount_vector[0]<3:
    score+=facecount_vector[0]*100
  if facecount_vector[4]<3:
    score+=facecount_vector[4]*50
  return score

def expected_value(n):
  sum=0
  dice=[]
  for i in range(0,n): #makes a vector n long with only 1's
    dice.append(1)
  while dice[n-1] !=7: #makes every possible combination of dice

    sum+= scoring( face_count_vector(dice) )
    dice[0]+=1
    for i in range(0,n-1):
      if dice[i]==7:
        dice[i]=1
        dice[i+1]+=1

  return sum /6**n

def allowed_counts(face,count):#This function works on one dice and returns the allowed moves that can be made
  allowed_list=[]
  if face ==1 or face==5:
    for i in range (0,count+1):
      allowed_list.append(i)
    return allowed_list
  else:
    if count>=3:
      allowed_list.append(0)
      for i in range (3,count+1):
        allowed_list.append(i)
      return allowed_list
    else:
      allowed_list.append(0)
      return allowed_list

def allowed_options(fcv):#this takes a face count vector, and outputs possible moves, using allowed_counts function
  options =[]
  keeps =[]
  if fcv[0:5]==[1,1,1,1,1]:#12345 case
    keeps.append(tuple(fcv))
  if fcv[1:6]==[1,1,1,1,1]:#23456 case
    keeps.append(tuple(fcv))
  for face,count in list(enumerate(fcv,1)): #goes through the pairs of list(enumerate(fcv,1). Lists are (face,count)
  # and makes the first number face, and the second count
    options.append(allowed_counts(face,count))
  candidates=list(itertools.product(*options))
  for k in candidates:
    if sum(k)!=0:
      keeps.append(k)
  return keeps

def scoring_allowed_options(fcv,keeps):# scoring_allowed_options([1,0,3,0,1,0], allowed_options([1,0,3,0,1,0]))
  scored =[]
  for k in keeps:
    points=scoring(list(k))
    dice_left=sum(fcv)-sum(k)
    scored.append((points, dice_left))
  return scored

E={}#lookup
for n in range(1,6):
  E[n]=expected_value(n)
P_bust={1:4/6,2:16/36,3: 60/216,4:204/1296, 5:600/7776}

def value (points, dice):
  if dice==0:
    dice =5
  bank = points
  roll=points+E[dice]-points*P_bust[dice]
  if roll>bank:
    return roll
  else:
    return bank


def choose_best(options):#needs scoring_allowed_options list
  if len(options)==0:
    print("bust")
    return 0
  best_choice=options[0]
  best_value=value(options[0][0],options[0][1])
  for points, n in (options):
    if (value(points,n))>(best_value):
      best_value=value(points,n)
      best_choice =(points,n)

  return best_choice

random_roll=roll(5)
random_face_vector=face_count_vector(random_roll)
options=scoring_allowed_options(random_face_vector,allowed_options(random_face_vector))
best=choose_best(options)

print(random_roll)
print(random_face_vector)
print(options)
print(best)