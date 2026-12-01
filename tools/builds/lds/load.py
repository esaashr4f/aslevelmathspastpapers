import openpyxl, warnings, json
warnings.filterwarnings('ignore')
wb=openpyxl.load_workbook('/home/user/aslevelmathspastpapers/resources/large-data-set-h230-h240.xlsx',data_only=True)
def sheet(name,ncol):
    ws=wb[name]; rows=list(ws.iter_rows(values_only=True))
    hdr=[h.replace('\n','').strip() if h else h for h in rows[0][:ncol]]
    out=[]
    for r in rows[1:]:
        if r[0] is None: continue
        out.append(dict(zip(hdr,r[:ncol])))
    return hdr,out
H11,T11=sheet('Method of Travel by LA 2011',17)
H01,T01=sheet('Method of travel by LA 2001',15)
HA11,A11=sheet('Age structure by LA 2011',22)
HA01,A01=sheet('Age Structure by LA 2001',22)
LA='local authority: district / unitary'
METHODS=['Work mainly at or from home','Underground, metro, light rail, tram','Train','Bus, minibus or coach','Taxi','Motorcycle, scooter or moped','Driving a car or van','Passenger in a car or van','Bicycle','On foot','Other method of travel to work']
AGES=HA11[4:20]
TOT='All Categories of people in employment'
def num(v): return 0 if v in ('-',None) else v
