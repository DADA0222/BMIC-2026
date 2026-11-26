A={1,2,3}
B={2,4,6}
f={ 1:2 , 2:4 , 3:6}
is_injective = ( len(set(f.values())) == len(f.values()) )
is_surjective = ( set(f.values()) == B )
is_bijective = is_injective and is_surjective
print("INJECTIVE" , is_injective)
print("SURJECTIVE" , is_surjective)
print("BIJECTIVE" , is_bijective)