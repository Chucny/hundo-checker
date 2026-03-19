from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

# hundo cp list

standard_legendary_hundos = [
    ["articuno", 1743], ["zapdos", 2015], ["moltres", 1980], 
    ["mewtwo", 2387], ["raikou", 1972], ["entei", 1984], 
    ["suicune", 1703], ["lugia", 2115], ["ho-oh", 2207], 
    ["regirock", 1784], ["regice", 1784], ["registeel", 1398], 
    ["latias", 2006], ["latios", 2178], ["kyogre", 2351], 
    ["groudon", 2351], ["rayquaza", 2191], ["uxie", 1442], 
    ["mesprit", 1747], ["azelf", 1834], ["dialga", 2307], 
    ["palkia", 2280], ["heatran", 2145], ["regigigas", 2483], 
    ["giratina altered", 1931], ["giratina origin", 2105], 
    ["cresselia", 1633], ["cobalion", 1721], ["terrakion", 2113], 
    ["virizion", 1721], ["tornadus incarnate", 1911], ["tornadus therian", 1837], 
    ["thundurus incarnate", 1911], ["thundurus therian", 2091], 
    ["reshiram", 2307], ["zekrom", 2307], ["landorus incarnate", 2050], 
    ["landorus therian", 2241], ["kyurem", 2042], ["xerneas", 2160], 
    ["yveltal", 2160], ["zygarde", 2030], ["tapu koko", 1975], 
    ["tapu lele", 1996], ["tapu bulu", 1953], ["tapu fini", 1632], 
    ["solgaleo", 2557], ["lunala", 2557], ["nihilego", 2259], 
    ["buzzwole", 1977], ["pheromosa", 1624], ["xurkitree", 2237], 
    ["celesteela", 1772], ["kartana", 2101], ["guzzlord", 1650], 
    ["stakataka", 1882], ["blacephalon", 1882], ["necrozma", 2104], 
    ["zacian hero", 2188], ["zamazenta hero", 2188], ["regieleki", 1602], ["regidrago", 1699]
]





boosted_legendary_hundos = [
    ["articuno", 2179], ["zapdos", 2519], ["moltres", 2475], 
    ["mewtwo", 2984], ["raikou", 2466], ["entei", 2480], 
    ["suicune", 2129], ["lugia", 2645], ["ho-oh", 2759], 
    ["regirock", 2230], ["regice", 2230], ["registeel", 1748], 
    ["latias", 2508], ["latios", 2723], ["kyogre", 2939], 
    ["groudon", 2939], ["rayquaza", 2739], ["uxie", 1803], 
    ["mesprit", 2184], ["azelf", 2293], ["dialga", 2884], 
    ["palkia", 2850], ["heatran", 2681], ["regigigas", 3104], 
    ["giratina altered", 2414], ["giratina origin", 2631], 
    ["cresselia", 2041], ["cobalion", 2151], ["terrakion", 2641], 
    ["virizion", 2151], ["tornadus incarnate", 2389], ["tornadus therian", 2296], 
    ["thundurus incarnate", 2389], ["thundurus therian", 2614], 
    ["reshiram", 2884], ["zekrom", 2884], ["landorus incarnate", 2563], 
    ["landorus therian", 2801], ["kyurem", 2553], ["xerneas", 2701], 
    ["yveltal", 2701], ["zygarde", 2537], ["tapu koko", 2470], 
    ["tapu lele", 2496], ["tapu bulu", 2441], ["tapu fini", 2041], 
    ["solgaleo", 3196], ["lunala", 3196], ["nihilego", 2824], 
    ["buzzwole", 2472], ["pheromosa", 2030], ["xurkitree", 2796], 
    ["celesteela", 2215], ["kartana", 2626], ["guzzlord", 2062], 
    ["stakataka", 2353], ["blacephalon", 2353], ["necrozma", 2630], 
    ["zacian hero", 2735], ["zamazenta hero", 2735], ["regieleki", 2002], ["regidrago", 2124]
]







class app(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')
        
        # Create widgets
        self.label = Label(text="Hundo Checker")
        self.input = TextInput(hint_text="CP")
		self.pokemon = TextInput(hint_text="Pokemon name")
        self.btn = Button(text="Submit")
        self.label2 = Label(text="")
        # BINDING: Connect button click to a function
        self.btn.bind(on_release=self.on_click)
        
        layout.add_widget(self.label)
        layout.add_widget(self.input)
		layout.add_widget(self.pokemon)
        layout.add_widget(self.btn)
		layout.add_widget(self.label2)
        return layout

    # Method called on click
    def on_click(self, instance):
	    hundo = False
	    cp = self.input.text
		cp = int(cp)
		pokemon_name = self.pokemon.text
		pokemon_name = pokemon_name.lower()
		for p in standard_legendary_hundos:
			if p[0] == pokemon_name:
				if p[1] == cp:
					hundo = True
			else:
				self.label2.text = "Not a valid Pokemon name. "
		if hundo == False:
			for r in boosted_legendary_hundos:
				if r[0] == pokemon_name:
					if r[1] == cp:
						hundo = True
				else:
					self.label2.text = "Not a valid Pokemon name."
		if hundo == True:
			self.label2.text = "HUNDO! " + pokemon_name + " CP" + cp + " 15/15/15"
		else:
			self.label2.text = "Not hundo. " + pokemon_name + " CP" + cp
		

        

if __name__ == "__main__":
    app().run()
