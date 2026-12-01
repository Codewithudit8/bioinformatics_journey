class Car:
  def __init__(self,model,color,mpg):
    self.model=model
    self.color=color
    self.mpg=mpg
  condition = "new"
  def drive_car(self):
    self.condition="used"

  def display_car(self):
    print ("this is a %s %s with %s mpg." % (self.color,self.m>
class ElectricCar(Car):
  def __init__(self,model,color,mpg,battery_type):
    self.model=model
    self.color=color
    self.mpg=mpg
    self.battey_type=battery_type
    super().__init__(model,color,mpg)
  def drive_car(self):
    self.condition="like new"
my_car = ElectricCar("Delorean","silver",88,"molten salt")
print (my_car.condition)
my_car.drive_car()
print (my_car.condition)
class Point3D(object):
  def __init__(self,x,y,z):
    self.x=x
    self.y=y
    self.z=z
  def __refr__(self):
     return (f"{x},{y},{z}")
my_point=Point3D(1,2,3)
print (my_point)
print ("see it to believe it ")

mera_list=[i ** 3 for i in range(1,11)]
f= open("output.txt","w")
for i in mera_list:
  f.write(str(i) + "\n")
f.close()
my_file=open("output.txt","r+")
my_file.write("Data to be written")
my_file.close()
my_list=[i ** 2 for i in range(1,11)]
my_file=open("output.txt","w")
for i in my_list:
  my_file.write(str(i) + "\n")
my_file.close()

my_file=open("output.txt","r")
print (my_file.read())
my_file.close()
my_file = open("text.txt","r")
print (my_file.readline())
print (my_file.readline())
print (my_file.readline())
my_file.close()
with open("text.txt","w") as textfile:
  textfile.write("Success!")
  with open("text.txt", "w") as my_file:
  my_file.write("My Data!")

# The file is automatically closed once the 'with' block ends
print(my_file.closed)

    
