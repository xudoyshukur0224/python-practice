# Amaliyot 
# 1.
otam = {'ismi':'Ixtiyor', 'tugilgan yil':1983,'viloyat':'xorazm'}
print(f"Otamning ismi {otam['ismi'].title()}, {otam['tugilgan yil']}-yilda, {otam['viloyat'].title()} viloyatida tug'ilgan")

onam = {'ismi':'Baxtigul', 'tugilgan yil':1987,'viloyat':'xorazm'}
print(f"Onamning ismi {onam['ismi'].title()}, {onam['tugilgan yil']}-yilda, {onam['viloyat'].title()} viloyatida tug'ilgan")

apkam = {'ismi':'Shahruza', 'tugilgan yil':2009,'viloyat':'xorazm'}
print(f"Apkamning ismi {apkam['ismi'].title()}, {apkam['tugilgan yil']}-yilda, {apkam['viloyat'].title()} viloyatida tug'ilgan")

ukam = {'ismi':'Shahriyor', 'tugilgan yil':2016,'viloyat':'xorazm'}
print(f"Ukamning ismi {ukam['ismi'].title()}, {ukam['tugilgan yil']}-yilda, {ukam['viloyat'].title()} viloyatida tug'ilgan") 

# 2.
otam = {'ismi': 'Ixtiyor', 'sevimli taom': 'manti'}
print(f"Otamning sevimli taomi {otam['sevimli taom']}")

onam = {'ismi': 'Baxtigul', 'sevimli taom': 'osh'}
print(f"Onamning sevimli taomi {onam['sevimli taom']}")

apkam = {'ismi': 'Shahruza', 'sevimli taom': 'shashlik'}
print(f"Apkamning sevimli taomi {apkam['sevimli taom']}")

ukam = {'ismi': 'Shahriyor', 'sevimli taom': 'somsa'}
print(f"Ukamning sevimli taomi {ukam['sevimli taom']}") 

# 3. 
python= {
    'integer':"Butun son",
    'float':"O'nlik son",
    'string':"Matn",
    'if':"Agar",
    'else':"Aks holda",
    'elif':"Aks holda agar"
    }  
print(python) 

# 4.
kalit = int(input("Kalit soz kiriting: "))
if kalit in python:
    print(f"{kalit} ning tarjimasi {python[kalit]}")