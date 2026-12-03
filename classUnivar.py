class Univariate():
    def quanQual(dataset):
        quan=[]
        qual=[]
        for a in dataset.columns:
            if dataset[a].dtype=="O":
                   #print("qual")
                   qual.append(a)
            else:
                 #print('quan')
                 quan.append(a) 
        return quan,qual