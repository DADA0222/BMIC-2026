A = {1,2,3}
R = {(1,1) , (2,2) , (3,3) , (1,2) , (2,1)}
is_reflexive = all((a,a) in R for a in A)
is_symmetric = all((a,b) in R for (b,a) in R)
is_transitive = all((a,c) in R for (a,b) in R for (x,c) in R  if b==x)
is_equivalence = is_transitive and is_symmetric and is_reflexive
print("Reflexive :" , is_reflexive)
print("Symmetric :" , is_symmetric)
print("Transitive :" , is_transitive)
print("Equivalence :" , is_equivalence )