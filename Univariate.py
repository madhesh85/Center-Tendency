class Univariate():
    def quanQual(dataset):
        Quan=[]
        Qual=[]
        for a in dataset.columns:
            #print(columnName)
            if dataset[a].dtype == "O":
                #print ("Qual")
                Qual.append(a)
            else: 
                #print ("Quan")
                Quan.append(a)
        return Quan,Qual

