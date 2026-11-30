class Area(object):
  "it will calculate area of triangle"
  def __init__(self,height,base):
    self.height=height
    self.base=base
  def area_cal(self):
    self.area=0.5*self.height*self.base
    return self.area
rectangle1=Area(40,30)
print ("area of triangle is ",rectangle1.area_cal())
class Perimeter(Area):
  def __init__(self,height,base,hypotenious):
    super().__init__(height,base)
    self.hypotenious=hypotenious
  def cal(self):
    self.perimeter=self.height+self.base+self.hypotenious
    return self.perimeter
triangle=Perimeter(3,2,5)
print ("perimeter and area is ",triangle.cal())
print ("lambda expression,list items,list comprehension revisi>
dna_segments = {
    "promoter": "TATAAT",
    "start_codon": "ATG",
    "exon_1": "GCGTACGTAGCT",
    "stop_codon": "TAA"
}
print (dna_segments.items())
for i,j in dna_segments.items():
  print (f"segment {i},sequence {j}")

print (f"key ",list(dna_segments.keys()))
even=[x for x in range(1,100) if x%2==0 ]
print (even)
