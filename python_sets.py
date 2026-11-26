A={1,2,3,4}
B={3,4,5,6}
print("Union of given sets is " , A|B)
print("Intersection of given sets is " , A & B)
cartesian_product = [(a,b) for a in A , for b in B]
print("Cartesian product is " , cartesian_product)
print("Difference" ,A-B)