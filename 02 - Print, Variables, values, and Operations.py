User_Name = "Astarot"
Level = 0
Class = "Wizard"
Pet = True
Enemies_killed = 20

print(f'{User_Name} is a level {Level} {Class} with a pet: {Pet}')

if Enemies_killed >=1:
    Level += Enemies_killed * 0.1
print(f'{User_Name} is a level {Level} {Class} with a pet: {Pet}')