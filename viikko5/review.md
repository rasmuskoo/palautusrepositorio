# Copilot PR katselmointi

Tehtävänä oli tehdä GitHub Copilotilla katselmointi pull requestiin, joka refaktoroi `tennis_game.py`:n. Copilotin taso oli Lite kuten ohjeistettu. Copilot antoi "Changes recomended" -kommentin, jonka sisällä oli yksi Medium tason kommentti.

## Mitä huomioita Copilot teki koodista

Copilot huomasi, että `won_point`oli päässyt muuttumaan refaktoroinnissa. Alkuperäinen koodi vertasi parametria merkkijonoon `"player1"`, kun refaktoroinnissa annoin sille konstruktorin nimen `self.player1_name`. Testit menivät silti läpi, koska testeissä pelaajien nimet ovat `"player1"`ja `"player2"`, mutta muilla nimillä toiminto muuttui. 

## Olivatko ehdotetut muutokset hyviä

Kyllä. Copilot tarjosi muutosvaihtoehdoiksi palata alkuperäiseen tai muuttaa `won_point` metodia. Valitsin palata alkuperäiseen, koska refaktoroinnin ei pitänyt muuttaa toimintaa, eikä testeihin saanut koskea. Korjaus oli yhdellä rivillä.

## Kuinka hyödylliseksi koin katselmoinnin

Koin katselmoinnin hyödylliseksi ja se osoitti myös että emme voi aina luottaa vain siihen että testit menevät läpi, vaan tarvitaan joko katselmointia tai toiminnalisuuden testaamista käytännössä, jotta voidaan varmistua siitä että kaikki on kuten pitää.

## Huomasiko Copilot jotain, minkä olisin itse jättänyt huomaamatta? Jäikö siltä jotain huomaamatta?

Huomasi. Pidin muutosta `self.player1_name` parannuksena, enkä tullut ajatelleeksi, että se on käytöksen muutos. Testit eivät paljastaneet sitä, koska niissä nimet sattuvat olemaan samat kuin merkkijonot.

## Copilot verrattuna tiimikaveriin

Virheen tekeminen ei tietenkään tuntunut kivalta, mutta kommentti oli selkeä ja siitä oli heti helppo nähdä millä rivillä ja missä kohdassa riviä virhe oli. Kone on myös helppo laittaa korjaamaan sen huomaama virhe ilman sen suurempaa miettimistä kun GitHub tarjoaa korjausnappia heti kommentissa. 

En ole itsessäni huomannut että reagoisin eri tavalla ihmisen tai tekoälyn jättämään kommenttiin pull requesteissa. Päällimmäinen tunteeni on aina ollut "miten saatoin jättää jotain näin yksinkertaista huomaamatta". Copilotin kommentti on siitä hyvä, että se keskittyy puhtaasti koodiin, eikä kommentoi tekijää, joka voi olla ihmisillä inhimillinen virhe. Toisaalta Copilot ei myöskään kommentoinut mitään onnistumisia, mikä on ihmisille helppo tapa rohkaista tekijää jatkamaan virheestä huolimatta.