# Amaliyot
# 1.
# python_lugat = {
#    'Boolean':"Mantiqiy qiymat",
#    'Float':"O'nlik son",
#    'For': "Biror amalni qayta bajarish tsikli",
#    'If' : "Shartlarni tekshirish operatori",
#     'Integer':"Butun son",
#     'List':"Ro'yxat",
#     'String':"Matn",    
#     'Else':"Aks holda",
#     'Elif':"Aks holda agar",
#     'Dictionary':"Lug'at",
#     'Tuple':"O'zgarmas ro'yxat"

# }

# for key, value in sorted(python_lugat.items()):
#     print(f"{key} - {value}")

# 2.

davlatlar = {

    'O\'zbekiston':"Toshkent",  
    'AQSH':"Washington",
    'Rossiya':"Moskva",
    'Italiya':"Rim",
    'Fransiya':"Parij",
    'Ispaniya':"Madrid",
    'Germaniya':"Berlin",
    'Braziliya':"Brazilia",
    'Hindiston':"Dehli",
    'Xitoy':"Pekin",    
    'Afrika':"Kairo",
    'Yaponiya':"Tokio",
      
}
print("Davlatlar:")
for davlat in sorted(davlatlar.keys()):
    print(davlat.upper())
print("Poytaxtlar:")
for poytaxt in sorted(davlatlar.values()):
    print(poytaxt)

# 3.
key = input("Qaysi davlatning poytaxtini bilishni istaysiz?: ").lower()
if davlatlar.get(key) == None:
    print("Kechirasiz, bizda bu davlat haqida ma'lumot yo'q")
else:
    print(f"{key.title()}ning poytaxti {davlatlar[key].title()} shahri")