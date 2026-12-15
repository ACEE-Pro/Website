"""SEO layer: unique titles/descriptions, self canonicals, social tags, LocalBusiness + Breadcrumb JSON-LD.
Edits src/pages.json in place. Safe to re-run."""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE='https://aceepro.com'
p=f'{R}/src/pages.json'; m=json.load(open(p))
BIZ='ACEE Mobile Detailing'
T={
 '/gallery':('Before and After Car Detailing Photos | Northern Colorado | ACEE','Real before and after photos from ACEE Mobile Detailing jobs in Windsor, Fort Collins, Loveland and Greeley. Interior detailing, engine bays and headlight restoration.'),
 '/about':('About ACEE Mobile Detailing | Family-Owned in Windsor, CO','Meet Amos and Cassidy Baldwin, the family behind ACEE Mobile Detailing in Windsor, CO. Mobile and shop car detailing across Northern Colorado. Call (970) 545-8595.'),
 '/contact':('Contact ACEE Mobile Detailing | Windsor, CO | (970) 545-8595','Call or text (970) 545-8595 or email info@aceepro.com to book mobile car detailing in Windsor, Fort Collins, Loveland, Greeley and Northern Colorado.'),
 '/blog':('Car Detailing Tips & News | ACEE Mobile Detailing Blog','Car care tips for Northern Colorado drivers from ACEE Mobile Detailing in Windsor, CO: interior care, winter mag chloride, ceramic coating and more.'),
 '/careers':('Careers | Join ACEE Mobile Detailing in Windsor, CO','Now hiring auto detailers in Northern Colorado. Join the family-owned ACEE Mobile Detailing team based in Windsor, CO.'),
 '/partners':('Preferred Local Partners | ACEE Mobile Detailing','Trusted Northern Colorado businesses that partner with ACEE Mobile Detailing of Windsor, CO.'),
 '/packages/sonic-detail':('Sonic Detail Package | $150 Interior Car Detail | Windsor, CO','Sonic Detail from ACEE Mobile Detailing: a fast interior reset for $150, or $250 with exterior. Mobile service in Windsor and Northern Colorado.'),
 '/packages/deluxe-detail':('Deluxe Detail Package | Full Interior Detail | Windsor, CO','Deluxe Detail: every interior surface cleaned, shampooed and protected, from $235. Add exterior from $435. Mobile detailing in Windsor and Northern Colorado.'),
 '/packages/acee-signature':('ACEE Signature Detail | Premium Full Detail + Ceramic | Windsor, CO','Our top package: steam cleaning, ozone treatment, paint enhancement and 1-year ceramic coating. Interior from $425. Windsor and Northern Colorado.'),
 '/services/sonic-detail':('Sonic Detail Service | Quick Mobile Car Detail | Fort Collins & Windsor','Quick, affordable mobile car detailing in Fort Collins, Windsor and Northern Colorado. Interior from $150. Book online with ACEE Mobile Detailing.'),
 '/services/sonic-complete-detail':('Sonic Complete Detail | Interior + Exterior | Fort Collins & Windsor','Sonic Complete: interior reset plus hand wash, wheels and exterior glass. Mobile service in Fort Collins, Windsor and Northern Colorado.'),
 '/services/interior-detail':('Interior Car Detailing in Fort Collins & Windsor, CO | ACEE','Professional interior car detailing: vacuum, shampoo, stain and pet hair removal, leather care. Mobile service in Fort Collins, Windsor and Northern Colorado.'),
 '/services/ceramic-coating':('Ceramic Coating in Fort Collins & Windsor, CO | ACEE Mobile Detailing','Ceramic coating that protects your paint from Colorado sun, mag chloride and road grime. Serving Fort Collins, Windsor and Northern Colorado.'),
 '/services/paint-correction':('Paint Correction in Fort Collins & Windsor, CO | ACEE Mobile Detailing','Remove swirls, scratches and oxidation with professional paint correction. Serving Fort Collins, Windsor and Northern Colorado.'),
 '/services/headlight-restoration':('Headlight Restoration in Fort Collins & Windsor, CO | ACEE','Restore yellow, foggy headlights to clear for better looks and safer night driving. Mobile service in Fort Collins, Windsor and Northern Colorado.'),
 '/services/engine-bay-cleaning':('Engine Bay Cleaning in Fort Collins & Windsor, CO | ACEE','Safe, detailed engine bay cleaning and dressing. Mobile service in Fort Collins, Windsor and Northern Colorado by ACEE Mobile Detailing.'),
 '/services/trim-restoration':('Trim Restoration in Fort Collins & Windsor, CO | ACEE Mobile Detailing','Bring faded black plastic trim back to a rich, deep finish. Mobile service in Fort Collins, Windsor and Northern Colorado.'),
 '/service-area/fort-collins':('Mobile Car Detailing Fort Collins, CO | Interior, Exterior & Ceramic | ACEE','Top-rated mobile car detailing in Fort Collins, CO. We come to your home or work: interior detailing, exterior, ceramic coating and more. From $150. Call (970) 545-8595.'),
 '/service-area/loveland':('Mobile Car Detailing Loveland, CO | Interior, Exterior & Ceramic | ACEE','Mobile car detailing in Loveland, CO at your home or work. Interior detailing, exterior, ceramic coating and more from a 5-star, family-owned team. From $150.'),
 '/the-perfect-gift':('Car Detailing Gift Idea | ACEE Mobile Detailing x Audra Rose Floral','Give her more than flowers: a professional car detail from ACEE Mobile Detailing paired with Audra Rose Floral. Northern Colorado.'),
 '/zero-zero-two':('ACEE Mobile Detailing x Zero Zero Two | Play Hard. Drive Clean.','ACEE Mobile Detailing partners with Zero Zero Two. Get your car detailed while you play.'),
 '/404':('Page Not Found | ACEE Mobile Detailing',None),
}
HOODS={'city-park':'City Park','downtown-fort-collins':'Downtown Fort Collins','english-ranch':'English Ranch','fossil-lake':'Fossil Lake','hearthfire':'Hearthfire','old-town':'Old Town','provincetowne':'Provincetowne','rigden-farm':'Rigden Farm','timnath-ranch':'Timnath Ranch','university-park':'University Park'}
for k,n in HOODS.items():
    T[f'/service-area/fort-collins/{k}']=(f'Mobile Car Detailing in {n}, Fort Collins | ACEE Mobile Detailing',f'Mobile car detailing in {n}, Fort Collins, CO. We come to your driveway or office for interior, exterior and ceramic coating. Call (970) 545-8595.')
SHARE=f'{SITE}/images/acee-mobile-detailing-share-image.png'
BUSINESS={"@context":"https://schema.org","@type":"AutoWash","@id":f"{SITE}/#business","name":BIZ,"legalName":"ACEE Mobile Detailing LLC",
 "url":SITE+"/","telephone":"+1-970-545-8595","email":"info@aceepro.com","image":SHARE,"logo":f"{SITE}/images/acee-mobile-detailing-logo.png","priceRange":"$$",
 "address":{"@type":"PostalAddress","streetAddress":"7287 Greenridge Rd Unit 2B","addressLocality":"Windsor","addressRegion":"CO","postalCode":"80550","addressCountry":"US"},
 "geo":{"@type":"GeoCoordinates","latitude":40.5853,"longitude":-105.0844},
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
 "founder":[{"@type":"Person","name":"Amos Baldwin"},{"@type":"Person","name":"Cassidy Baldwin"}],
 "areaServed":[{"@type":"AdministrativeArea","name":"Larimer County, CO"},{"@type":"AdministrativeArea","name":"Weld County, CO"}]+[{"@type":"City","name":c+", CO"} for c in ["Windsor","Fort Collins","Loveland","Greeley","Timnath","Wellington","Severance","Johnstown","Berthoud","Laporte","Milliken","Evans","Eaton"]],
 "hasOfferCatalog":{"@type":"OfferCatalog","name":"Detailing packages","itemListElement":[
   {"@type":"Offer","name":"Sonic Detail - Interior Only","price":"150","priceCurrency":"USD","url":SITE+"/packages/sonic-detail"},
   {"@type":"Offer","name":"Sonic Detail - Interior + Exterior","price":"250","priceCurrency":"USD","url":SITE+"/packages/sonic-detail"},
   {"@type":"Offer","name":"Deluxe Detail - Interior Only","price":"235","priceCurrency":"USD","url":SITE+"/packages/deluxe-detail"},
   {"@type":"Offer","name":"Deluxe Detail - Interior + Exterior","price":"435","priceCurrency":"USD","url":SITE+"/packages/deluxe-detail"},
   {"@type":"Offer","name":"ACEE Signature - Interior Only","price":"425","priceCurrency":"USD","url":SITE+"/packages/acee-signature"},
   {"@type":"Offer","name":"ACEE Signature - Interior + Exterior","price":"850","priceCurrency":"USD","url":SITE+"/packages/acee-signature"}]},
 "knowsAbout":["car detailing","mobile detailing","interior detailing","ceramic coating","paint correction","headlight restoration","trim restoration","engine bay cleaning"],
 "sameAs":["https://www.instagram.com/acee_mobile_detailing","https://www.facebook.com/share/1BfzEzGjL2/","https://youtube.com/@aceemobiledetailing","https://www.tiktok.com/@acee.mobile.detailing","https://www.bbb.org/us/co/fort-collins/profile/auto-detailing/acee-mobile-detailing-llc-0805-46153288"]}
def crumbs(route,title):
    if route in ('/','/404'): return None
    parts=route.strip('/').split('/'); items=[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"}]
    acc=''
    for i,pt in enumerate(parts):
        acc+='/'+pt; nm=title.split(' | ')[0] if i==len(parts)-1 else pt.replace('-',' ').title()
        if acc in ('/packages','/services'): continue
        items.append({"@type":"ListItem","position":len(items)+1,"name":nm,"item":SITE+acc})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}
for route,e in m.items():
    if route in T:
        t,d=T[route]; e['title']=t
        if d: e['description']=d
    url=SITE+('/' if route=='/' else route)
    e['canonical']=None if route=='/404' else url
    if route=='/service-areas/windsor': e['canonical']=SITE+'/service-area/windsor'; e['sitemap']=False
    if route=='/services/sonic-complete-detail': e['canonical']=SITE+'/services/sonic-detail'; e['sitemap']=False
    if route=='/404': e['noindex']=True
    e['og']={'type':'website','site_name':BIZ,'title':e['title'],'description':e.get('description') or '','url':e['canonical'] or SITE+'/','image':SHARE}
    e['twitter']={'card':'summary_large_image','title':e['title'],'description':e.get('description') or '','image':SHARE}
    e['jsonld']=[BUSINESS] if route=='/' else [x for x in [{"@context":"https://schema.org","@id":f"{SITE}/#business","@type":"AutoWash","name":BIZ,"url":SITE+"/","telephone":"+1-970-545-8595"} , crumbs(route,e['title'])] if x]
    if route.startswith(('/services/','/packages/')) and route!='/services/sonic-complete-detail':
        e['jsonld'].append({"@context":"https://schema.org","@type":"Service","name":e['title'].split(' | ')[0],"serviceType":e['title'].split(' | ')[0].split(' in ')[0],
          "description":e.get('description') or '',"url":url,"provider":{"@id":f"{SITE}/#business"},
          "areaServed":[{"@type":"AdministrativeArea","name":"Larimer County, CO"},{"@type":"AdministrativeArea","name":"Weld County, CO"},{"@type":"City","name":"Windsor, CO"}]})
    if route.startswith('/service-area/'):
        town=e['title'].split(' | ')[0].replace('Mobile Car Detailing in ','').replace('Mobile Detailing ','').strip()
        e['jsonld'].append({"@context":"https://schema.org","@type":"Service","name":f"Mobile car detailing in {town}","serviceType":"Mobile car detailing","url":url,"provider":{"@id":f"{SITE}/#business"},"areaServed":{"@type":"City","name":town}})
    e['geo']={"geo.region":"US-CO","geo.placename":"Windsor","geo.position":"40.5853;-105.0844","ICBM":"40.5853, -105.0844"}
    if e.get('article'): e['jsonld'].append(e['article']); e['og']['type']='article'
    if route=='/404': e['jsonld']=[]
json.dump(m,open(p,'w'),indent=1)
# keep the footer's Windsor link on the canonical URL
f=f'{R}/src/partials/footer.html'; s=open(f).read(); open(f,'w').write(s.replace('href="/service-areas/windsor"','href="/service-area/windsor"'))
print('ok',len(m))
