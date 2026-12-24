# Each species: (coefficient, molar mass g/mol). Extent = moles / coefficient.
REACTIONS={
 "2H2 + O2 -> 2H2O":({"H2":(2,2.016),"O2":(1,31.998)},{"H2O":(2,18.015)}),
 "N2 + 3H2 -> 2NH3":({"N2":(1,28.014),"H2":(3,2.016)},{"NH3":(2,17.031)}),
 "CH4 + 2O2 -> CO2 + 2H2O":({"CH4":(1,16.043),"O2":(2,31.998)},{"CO2":(1,44.009),"H2O":(2,18.015)}),
}
def analyse(reactants,products,grams):
    extents={n:(grams[n]/mass)/coef for n,(coef,mass) in reactants.items()}
    limiting=min(extents,key=extents.get); extent=extents[limiting]
    yields={n:extent*coef*mass for n,(coef,mass) in products.items()}
    leftover={n:grams[n]-extent*coef*mass for n,(coef,mass) in reactants.items()}
    return limiting,yields,leftover
def percent_yield(actual,theoretical): return actual/theoretical*100
def main():
    for label,grams in [("2H2 + O2 -> 2H2O",{"H2":2.0,"O2":32.0}),("N2 + 3H2 -> 2NH3",{"N2":28.0,"H2":10.0}),("CH4 + 2O2 -> CO2 + 2H2O",{"CH4":16.0,"O2":80.0})]:
        limiting,yields,leftover=analyse(*REACTIONS[label],grams)
        print(label,"| inputs",grams,"| limiting:",limiting,"| theoretical:",{k:round(v,2) for k,v in yields.items()},"| leftover g:",{k:round(v,2) for k,v in leftover.items()})
    limiting,yields,_=analyse(*REACTIONS["2H2 + O2 -> 2H2O"],{"H2":2.0,"O2":32.0})
    print("If 16.0 g water actually forms, percent yield =",round(percent_yield(16.0,yields["H2O"]),1),"%")
    assert limiting=="H2" and abs(yields["H2O"]-17.87)<0.05
    assert percent_yield(9,18)==50
    print("Self-check passed.")
if __name__=="__main__": main()
