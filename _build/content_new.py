# -*- coding: utf-8 -*-
"""Five texts added to the website in Dec 2026: Shiv Tandav Stotram, Lingashtakam, Ram Raksha Stotra,
Bajrang Baan and the Navdurga mantras. Texts follow sanskritdocuments.org (Bajrang Baan: the Gita Press text
as given there; Navdurga names: Devi Kavach, Gita Press Durga Saptashati). Meanings are original.

Each stanza is (label, Devanagari, meaning). The Devanagari keeps one printed line per line.
Pages are made by build_new.py from this file until the main builder can read it."""

NEW = [
dict(slug='shiv-tandav-stotram', title='Shiv Tandav Stotram', hi='शिव ताण्डव स्तोत्रम्', deity='Shiva', kind='stuti', sanskrit=True,
 img='shiva', days=['Monday'], fest=['Mahashivratri', 'Shravan Mondays', 'Pradosh'],
 about="A Sanskrit hymn traditionally credited to Ravana, the king of Lanka and a great devotee of Shiva. The story goes that he tried to lift Mount Kailash, was pinned beneath it, and sang these verses until Shiva, pleased, set him free. Its rolling, drum-like rhythm follows the beat of Shiva's cosmic dance, the Tandava. The last two verses tell the reward of reciting it, especially at the end of evening worship on Pradosh.",
 stanzas=[
 ('1', """जटाटवीगलज्जलप्रवाहपावितस्थले
गलेऽवलम्ब्य लम्बितां भुजङ्गतुङ्गमालिकाम्।
डमड्डमड्डमड्डमन्निनादवड्डमर्वयं
चकार चण्डताण्डवं तनोतु नः शिवः शिवम्॥""",
  "Where the Ganga pours down through the forest of his matted hair and makes the ground holy, a great serpent hangs at his throat like a garland. His damaru sounds 'damad, damad, damad', and he dances the fierce Tandava. May Shivji bring us all that is good."),
 ('2', """जटाकटाहसम्भ्रमभ्रमन्निलिम्पनिर्झरी-
विलोलवीचिवल्लरीविराजमानमूर्द्धनि।
धगद्धगद्धगज्ज्वलल्ललाटपट्टपावके
किशोरचन्द्रशेखरे रतिः प्रतिक्षणं मम॥""",
  "The river of the gods whirls in the deep bowl of his matted hair and its restless waves shine on his head. Fire blazes 'dhagad, dhagad' across his broad forehead, and a young crescent moon is his crown. My love for him grows with every moment."),
 ('3', """धराधरेन्द्रनन्दिनीविलासबन्धुबन्धुर-
स्फुरद्दिगन्तसन्ततिप्रमोदमानमानसे।
कृपाकटाक्षधोरणीनिरुद्धदुर्धरापदि
क्वचिद्दिगम्बरे मनो विनोदमेतु वस्तुनि॥""",
  "His heart delights in Parvati, the daughter of the king of mountains, and his joy fills the far horizons. A single glance of his mercy holds back troubles no one else could stop. May my mind find its happiness in him, the one clothed only by the directions."),
 ('4', """जटाभुजङ्गपिङ्गलस्फुरत्फणामणिप्रभा-
कदम्बकुङ्कुमद्रवप्रलिप्तदिग्वधूमुखे।
मदान्धसिन्धुरस्फुरत्त्वगुत्तरीयमेदुरे
मनो विनोदमद्भुतं बिभर्तु भूतभर्तरि॥""",
  "The gems on the hoods of the tawny snakes in his hair cast a red glow, like kumkum on the faces of the maidens of the directions. He wears the shining hide of a maddened elephant as his upper cloth. May my mind take wondrous delight in him, the lord of all beings."),
 ('5', """सहस्रलोचनप्रभृत्यशेषलेखशेखर-
प्रसूनधूलिधोरणीविधूसराङ्घ्रिपीठभूः।
भुजङ्गराजमालया निबद्धजाटजूटकः
श्रियै चिराय जायतां चकोरबन्धुशेखरः॥""",
  "The ground at his feet is grey with pollen from the flowers on the heads of Indra and all the gods as they bow to him. His matted hair is tied up with the king of serpents. May he who wears the moon, the friend of the chakora bird, give lasting good fortune."),
 ('6', """ललाटचत्वरज्वलद्धनञ्जयस्फुलिङ्गभा-
निपीतपञ्चसायकं नमन्निलिम्पनायकम्।
सुधामयूखलेखया विराजमानशेखरं
महाकपालि सम्पदे शिरो जटालमस्तु नः॥""",
  "The sparks of fire from his forehead swallowed up Kamadeva, the god of the five arrows, and the king of the gods bows before him. A sliver of the nectar-rayed moon shines on his head. May that head with its matted locks, the head of the great Kapali, bring us wealth."),
 ('7', """करालभालपट्टिकाधगद्धगद्धगज्ज्वल-
द्धनञ्जयाहुतीकृतप्रचण्डपञ्चसायके।
धराधरेन्द्रनन्दिनीकुचाग्रचित्रपत्रक-
प्रकल्पनैकशिल्पिनि त्रिलोचने रतिर्मम॥""",
  "The fire blazing 'dhagad, dhagad' on his fearsome forehead took mighty Kamadeva as its offering. He alone is the artist who paints ornamental patterns for Parvati, daughter of the king of mountains. My love is for the three-eyed one."),
 ('8', """नवीनमेघमण्डलीनिरुद्धदुर्धरस्फुरत्-
कुहूनिशीथिनीतमःप्रबन्धबद्धकन्धरः।
निलिम्पनिर्झरीधरस्तनोतु कृत्तिसिन्धुरः
कलानिधानबन्धुरः श्रियं जगद्धुरन्धरः॥""",
  "His throat is dark as a moonless midnight wrapped in fresh rain clouds. He carries the heavenly river, wears the elephant's hide, is made lovely by the moon, and bears the weight of the whole world. May he spread prosperity."),
 ('9', """प्रफुल्लनीलपङ्कजप्रपञ्चकालिमप्रभा-
ऽवलम्बिकण्ठकन्दलीरुचिप्रबद्धकन्धरम्।
स्मरच्छिदं पुरच्छिदं भवच्छिदं मखच्छिदं
गजच्छिदान्धकच्छिदं तमन्तकच्छिदं भजे॥""",
  "His throat glows dark as a pond of blue lotuses in full bloom. I worship him who cut down Kamadeva, destroyed the three cities, cuts the bonds of worldly life, broke Daksha's sacrifice, slew the elephant demon and Andhaka, and overcame Yama, the lord of death."),
 ('10', """अखर्वसर्वमङ्गलाकलाकदम्बमञ्जरी-
रसप्रवाहमाधुरीविजृम्भणामधुव्रतम्।
स्मरान्तकं पुरान्तकं भवान्तकं मखान्तकं
गजान्तकान्धकान्तकं तमन्तकान्तकं भजे॥""",
  "Like a bee he drinks the sweet nectar of the blossoms of Parvati, auspicious in every way. I worship him who ended Kamadeva, the three cities, the round of worldly life and Daksha's sacrifice, who ended the elephant demon and Andhaka, and who brought an end even to Yama."),
 ('11', """जयत्वदभ्रविभ्रमभ्रमद्भुजङ्गमश्वस-
द्विनिर्गमत्क्रमस्फुरत्करालभालहव्यवाट्।
धिमिद्धिमिद्धिमिद्ध्वनन्मृदङ्गतुङ्गमङ्गल-
ध्वनिक्रमप्रवर्तितप्रचण्डताण्डवः शिवः॥""",
  "Victory to Shiva! The fire on his fearsome forehead flares with the hissing breath of the snakes whirling around him, and his fierce Tandava keeps time with the deep, auspicious beat of the mridanga, 'dhimid, dhimid, dhimid'."),
 ('12', """दृषद्विचित्रतल्पयोर्भुजङ्गमौक्तिकस्रजोर्-
गरिष्ठरत्नलोष्ठयोः सुहृद्विपक्षपक्षयोः।
तृणारविन्दचक्षुषोः प्रजामहीमहेन्द्रयोः
समप्रवृत्तिकः कदा सदाशिवं भजाम्यहम्॥""",
  "A stone or a soft bed, a snake or a string of pearls, a precious gem or a lump of earth, a friend or an enemy, a blade of grass or a lotus-eyed beauty, a common subject or an emperor: when will I see them all alike and worship the ever-auspicious Shiva?"),
 ('13', """कदा निलिम्पनिर्झरीनिकुञ्जकोटरे वसन्
विमुक्तदुर्मतिः सदा शिरःस्थमञ्जलिं वहन्।
विलोललोललोचनो ललामभाललग्नकः
शिवेति मन्त्रमुच्चरन् कदा सुखी भवाम्यहम्॥""",
  "When will I live in a hollow among the groves beside the heavenly Ganga, free of wrong thinking, always holding my joined palms above my head, my eyes fixed on his beautiful forehead, chanting the mantra 'Shiva'? When will I be truly happy?"),
 ('14', """निलिम्पनाथनागरीकदम्बमौलमल्लिका-
निगुम्फनिर्भरक्षरन्मधूष्णिकामनोहरः।
तनोतु नो मनोमुदं विनोदिनीमहर्निशं
परश्रियः परं पदं तदङ्गजत्विषां चयः॥""",
  "Lovely with the honey dripping from the jasmine garlands of the heavenly maidens, the radiance of Shiva's form is the highest home of the highest glory. May it fill our minds with joy, day and night."),
 ('15', """प्रचण्डवाडवानलप्रभाशुभप्रचारणी
महाष्टसिद्धिकामिनीजनाऽवहूतजल्पना।
विमुक्तवामलोचनाविवाहकालिकध्वनिः
शिवेति मन्त्रभूषणा जगज्जयाय जायताम्॥""",
  "Bright as the great fire beneath the ocean, called out by the eight great siddhis, the sound at the wedding of Shiva and Parvati, adorned with the mantra 'Shiva', rises up. May it bring victory to the world."),
 ('Phalashruti', """इमं हि नित्यमेवमुक्तमुत्तमोत्तमं स्तवं
पठन्स्मरन्ब्रुवन्नरो विशुद्धिमेति सन्ततम्।
हरे गुरौ सुभक्तिमाशु याति नाऽन्यथा गतिं
विमोहनं हि देहिनां सुशङ्करस्य चिन्तनम्॥""",
  "Whoever reads, remembers or recites this finest of hymns every day is made pure for ever and quickly finds true devotion to Hara, the guru; there is no other way. Thinking of Shankar clears away the confusion of all embodied beings."),
 ('Phalashruti', """पूजावसानसमये दशवक्त्रगीतं
यः शम्भुपूजनपरं पठति प्रदोषे।
तस्य स्थिरां रथगजेन्द्रतुरङ्गयुक्तां
लक्ष्मीं सदैव सुमुखीं प्रददाति शम्भुः॥""",
  "Whoever recites this hymn of the ten-headed Ravana, devoted to Shambhu, at the close of worship on Pradosh is given by Shambhu a lasting, smiling Lakshmi, with chariots, elephants and horses."),
 ]),

dict(slug='lingashtakam', title='Lingashtakam', hi='लिङ्गाष्टकम्', deity='Shiva', kind='stuti', sanskrit=True,
 img='shiva', days=['Monday'], fest=['Mahashivratri', 'Shravan Mondays'],
 about="An eight-verse hymn to the Shivling, the form in which Shiva is worshipped in temples and homes. Every verse ends with 'tat pranamami sadashiva lingam', 'I bow to that linga of Sadashiva', so it is easy to learn and to sing together while offering water, milk or bel leaves to the linga. It is often attributed to Adi Shankaracharya.",
 stanzas=[
 ('1', """ब्रह्ममुरारिसुरार्चितलिङ्गं निर्मलभासितशोभितलिङ्गम्।
जन्मजदुःखविनाशकलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Worshipped by Brahma, Vishnu and the gods, pure, radiant and beautiful, it destroys the sorrow that comes with birth: I bow to that linga of Sadashiva."),
 ('2', """देवमुनिप्रवरार्चितलिङ्गं कामदहं करुणाकरलिङ्गम्।
रावणदर्पविनाशनलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Worshipped by the gods and the greatest sages, it burned up Kamadeva, it is full of compassion, and it humbled the pride of Ravana: I bow to that linga of Sadashiva."),
 ('3', """सर्वसुगन्धिसुलेपितलिङ्गं बुद्धिविवर्धनकारणलिङ्गम्।
सिद्धसुरासुरवन्दितलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Anointed with every kind of fragrance, it makes the mind grow wiser, and siddhas, gods and asuras all bow to it: I bow to that linga of Sadashiva."),
 ('4', """कनकमहामणिभूषितलिङ्गं फणिपतिवेष्टितशोभितलिङ्गम्।
दक्षसुयज्ञविनाशनलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Adorned with gold and great jewels, beautiful with the king of serpents coiled around it, it put an end to Daksha's grand sacrifice: I bow to that linga of Sadashiva."),
 ('5', """कुङ्कुमचन्दनलेपितलिङ्गं पङ्कजहारसुशोभितलिङ्गम्।
सञ्चितपापविनाशनलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Smeared with kumkum and sandal paste, lovely with garlands of lotuses, it destroys the sins gathered over a lifetime: I bow to that linga of Sadashiva."),
 ('6', """देवगणार्चितसेवितलिङ्गं भावैर्भक्तिभिरेव च लिङ्गम्।
दिनकरकोटिप्रभाकरलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Worshipped and served by the hosts of gods with feeling and devotion, it shines with the light of ten million suns: I bow to that linga of Sadashiva."),
 ('7', """अष्टदलोपरिवेष्टितलिङ्गं सर्वसमुद्भवकारणलिङ्गम्।
अष्टदरिद्रविनाशनलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Set within an eight-petalled lotus, the source from which everything arises, it removes the eight kinds of poverty: I bow to that linga of Sadashiva."),
 ('8', """सुरगुरुसुरवरपूजितलिङ्गं सुरवनपुष्पसदार्चितलिङ्गम्।
परात्परं परमात्मकलिङ्गं तत् प्रणमामि सदाशिवलिङ्गम्॥""",
  "Worshipped by Brihaspati, the guru of the gods, and by the best of the gods, always offered flowers from the gardens of heaven, beyond the highest, the Supreme Self itself: I bow to that linga of Sadashiva."),
 ('Phalashruti', """लिङ्गाष्टकमिदं पुण्यं यः पठेच्छिवसन्निधौ।
शिवलोकमवाप्नोति शिवेन सह मोदते॥""",
  "Whoever recites this holy Lingashtakam in Shiva's presence reaches Shiva's realm and rejoices there with him."),
 ]),

dict(slug='ram-raksha-stotra', title='Ram Raksha Stotra', hi='श्री राम रक्षा स्तोत्र', deity='Ram', kind='stuti', sanskrit=True,
 img='ram', days=['Daily'], fest=['Ram Navami', 'Chaitra Navratri'],
 about="A Sanskrit kavach, a shield of protection, in Shri Ram's name. The sage Budha Kaushika is said to have written it down one morning exactly as Shiva had recited it to him in a dream. After a short meditation on Ram, it asks him to guard each part of the body, then praises his names and ends with Shiva telling Parvati that one 'Ram' equals Vishnu's thousand names. Many families recite it every evening, and through Chaitra Navratri up to Ram Navami.",
 stanzas=[
 ('Viniyoga', """अस्य श्रीरामरक्षास्तोत्रमन्त्रस्य। बुधकौशिक ऋषिः।
श्रीसीतारामचन्द्रो देवता। अनुष्टुप् छन्दः।
सीता शक्तिः। श्रीमद् हनुमान कीलकम्।
श्रीरामचन्द्रप्रीत्यर्थे रामरक्षास्तोत्रजपे विनियोगः॥""",
  "Of this Ram Raksha Stotra: the seer is Budha Kaushika, the deity is Shri Sita-Ramchandra, the metre is anushtup, Sita is its power and Hanuman is its key. It is recited to please Shri Ramchandra."),
 ('Dhyana', """ध्यायेदाजानुबाहुं धृतशरधनुषं बद्धपद्मासनस्थं
पीतं वासो वसानं नवकमलदलस्पर्धिनेत्रं प्रसन्नम्।
वामाङ्कारूढसीतामुखकमलमिलल्लोचनं नीरदाभं
नानालङ्कारदीप्तं दधतमुरुजटामण्डनं रामचन्द्रम्॥""",
  "Meditate on Ramchandra: his arms reach to his knees, he holds bow and arrows and sits in the lotus posture, dressed in yellow, his eyes finer than fresh lotus petals, his face serene. Sita sits on his left and his eyes meet her lotus face. He is dark as a rain cloud, bright with many ornaments, crowned with matted hair."),
 ('1', """चरितं रघुनाथस्य शतकोटिप्रविस्तरम्।
एकैकमक्षरं पुंसां महापातकनाशनम्॥""",
  "The story of Raghunath runs to a hundred crore verses, and every single syllable of it wipes away even the gravest sin."),
 ('2', """ध्यात्वा नीलोत्पलश्यामं रामं राजीवलोचनम्।
जानकीलक्ष्मणोपेतं जटामुकुटमण्डितम्॥""",
  "Meditating on Ram, dark as a blue lotus, lotus-eyed, with Janaki and Lakshman beside him and a crown of matted hair,"),
 ('3', """सासितूणधनुर्बाणपाणिं नक्तञ्चरान्तकम्।
स्वलीलया जगत्त्रातुमाविर्भूतमजं विभुम्॥""",
  "holding sword, quiver, bow and arrows, the end of the demons who roam by night, the unborn, all-pervading Lord who came of his own will to protect the world,"),
 ('4', """रामरक्षां पठेत्प्राज्ञः पापघ्नीं सर्वकामदाम्।
शिरो मे राघवः पातु भालं दशरथात्मजः॥""",
  "the wise should recite this Ram Raksha, which destroys sin and grants every wish. May Raghav protect my head, and Dasharath's son my forehead."),
 ('5', """कौसल्येयो दृशौ पातु विश्वामित्रप्रियः श्रुती।
घ्राणं पातु मखत्राता मुखं सौमित्रिवत्सलः॥""",
  "May Kausalya's son protect my eyes and Vishwamitra's beloved my ears. May the guardian of the sacrifice protect my nose, and the one who loves Lakshman my mouth."),
 ('6', """जिह्वां विद्यानिधिः पातु कण्ठं भरतवन्दितः।
स्कन्धौ दिव्यायुधः पातु भुजौ भग्नेशकार्मुकः॥""",
  "May the treasure of knowledge protect my tongue, and the one Bharat bows to my throat. May the bearer of divine weapons protect my shoulders, and the one who broke Shiva's bow my arms."),
 ('7', """करौ सीतापतिः पातु हृदयं जामदग्न्यजित्।
मध्यं पातु खरध्वंसी नाभिं जाम्बवदाश्रयः॥""",
  "May Sita's lord protect my hands, and the one who overcame Parashuram my heart. May the slayer of Khara protect my middle, and Jambavan's refuge my navel."),
 ('8', """सुग्रीवेशः कटी पातु सक्थिनी हनुमत्प्रभुः।
ऊरू रघूत्तमः पातु रक्षःकुलविनाशकृत्॥""",
  "May Sugriva's lord protect my waist, and Hanuman's master my hips. May the best of the Raghus, destroyer of the demon clans, protect my thighs."),
 ('9', """जानुनी सेतुकृत्पातु जङ्घे दशमुखान्तकः।
पादौ बिभीषणश्रीदः पातु रामोऽखिलं वपुः॥""",
  "May the builder of the bridge protect my knees, and the slayer of ten-headed Ravana my shins. May the one who gave Vibhishan his kingdom protect my feet, and may Ram protect my whole body."),
 ('10', """एतां रामबलोपेतां रक्षां यः सुकृती पठेत्।
स चिरायुः सुखी पुत्री विजयी विनयी भवेत्॥""",
  "The good person who recites this protection, filled with Ram's strength, lives long and happily, is blessed with children, succeeds and stays humble."),
 ('11', """पातालभूतलव्योमचारिणश्छद्मचारिणः।
न द्रष्टुमपि शक्तास्ते रक्षितं रामनामभिः॥""",
  "Beings that move in the underworld, on earth or in the sky, and those that move in disguise, cannot even look at someone guarded by Ram's names."),
 ('12', """रामेति रामभद्रेति रामचन्द्रेति वा स्मरन्।
नरो न लिप्यते पापैर्भुक्तिं मुक्तिं च विन्दति॥""",
  "Whoever remembers him as 'Ram', 'Rambhadra' or 'Ramchandra' is not touched by sin, and gains both the joys of this life and liberation."),
 ('13', """जगज्जैत्रैकमन्त्रेण रामनाम्नाभिरक्षितम्।
यः कण्ठे धारयेत्तस्य करस्थाः सर्वसिद्धयः॥""",
  "Whoever keeps at the throat this prayer guarded by Ram's name, the one mantra that conquers the world, holds every success in the palm of the hand."),
 ('14', """वज्रपञ्जरनामेदं यो रामकवचं स्मरेत्।
अव्याहताज्ञः सर्वत्र लभते जयमङ्गलम्॥""",
  "Whoever remembers this Ram Kavach, called the Vajrapanjara, the diamond cage, finds that their word is respected everywhere and meets with victory and blessings."),
 ('15', """आदिष्टवान् यथा स्वप्ने रामरक्षामिमां हरः।
तथा लिखितवान् प्रातः प्रबुद्धो बुधकौशिकः॥""",
  "Just as Shiva told it to him in a dream, so Budha Kaushika wrote down this Ram Raksha when he woke in the morning."),
 ('16', """आरामः कल्पवृक्षाणां विरामः सकलापदाम्।
अभिरामस्त्रिलोकानां रामः श्रीमान् स नः प्रभुः॥""",
  "He is a garden of wish-fulfilling trees, the end of every misfortune, the delight of the three worlds. That glorious Ram is our Lord."),
 ('17', """तरुणौ रूपसम्पन्नौ सुकुमारौ महाबलौ।
पुण्डरीकविशालाक्षौ चीरकृष्णाजिनाम्बरौ॥""",
  "Young and handsome, gentle yet very strong, with wide lotus eyes, dressed in bark cloth and black deerskin,"),
 ('18', """फलमूलाशिनौ दान्तौ तापसौ ब्रह्मचारिणौ।
पुत्रौ दशरथस्यैतौ भ्रातरौ रामलक्ष्मणौ॥""",
  "living on fruit and roots, self-controlled, ascetics devoted to a disciplined life: these are Dasharath's sons, the brothers Ram and Lakshman."),
 ('19', """शरण्यौ सर्वसत्त्वानां श्रेष्ठौ सर्वधनुष्मताम्।
रक्षःकुलनिहन्तारौ त्रायेतां नो रघूत्तमौ॥""",
  "The refuge of every living being, the finest of all archers, the destroyers of the demon clans: may these two, the best of the Raghus, protect us."),
 ('20', """आत्तसज्जधनुषाविषुस्पृशावक्षयाशुगनिषङ्गसङ्गिनौ।
रक्षणाय मम रामलक्ष्मणावग्रतः पथि सदैव गच्छताम्॥""",
  "With bows strung and ready, hands on their arrows, quivers that never run empty at their sides, may Ram and Lakshman always walk ahead of me on the road to keep me safe."),
 ('21', """सन्नद्धः कवची खड्गी चापबाणधरो युवा।
गच्छन्मनोरथोऽस्माकं रामः पातु सलक्ष्मणः॥""",
  "Ready for battle, in armour, with sword, bow and arrows, ever young: may Ram, the wish of our hearts, walk before us with Lakshman and protect us."),
 ('22', """रामो दाशरथिः शूरो लक्ष्मणानुचरो बली।
काकुत्स्थः पुरुषः पूर्णः कौसल्येयो रघूत्तमः॥""",
  "Ram, son of Dasharath, the hero, the mighty one whom Lakshman follows, descendant of Kakutstha, the complete being, Kausalya's son, best of the Raghus,"),
 ('23', """वेदान्तवेद्यो यज्ञेशः पुराणपुरुषोत्तमः।
जानकीवल्लभः श्रीमानप्रमेयपराक्रमः॥""",
  "the one known through the Vedanta, lord of sacrifice, the ancient Supreme Person, Janaki's beloved, glorious, of boundless courage:"),
 ('24', """इत्येतानि जपन्नित्यं मद्भक्तः श्रद्धयान्वितः।
अश्वमेधाधिकं पुण्यं सम्प्राप्नोति न संशयः॥""",
  "my devotee who chants these names every day with faith, says Shiva, gains merit greater than an Ashvamedha sacrifice. Of this there is no doubt."),
 ('25', """रामं दूर्वादलश्यामं पद्माक्षं पीतवाससम्।
स्तुवन्ति नामभिर्दिव्यैर्न ते संसारिणो नराः॥""",
  "Those who praise Ram, dark as durva grass, lotus-eyed and dressed in yellow, with his divine names, are no longer bound to the round of worldly life."),
 ('26', """रामं लक्ष्मणपूर्वजं रघुवरं सीतापतिं सुन्दरं
काकुत्स्थं करुणार्णवं गुणनिधिं विप्रप्रियं धार्मिकम्।
राजेन्द्रं सत्यसन्धं दशरथतनयं श्यामलं शान्तमूर्तिं
वन्दे लोकाभिरामं रघुकुलतिलकं राघवं रावणारिम्॥""",
  "I bow to Ram, Lakshman's elder brother, best of the Raghus, Sita's beautiful lord, descendant of Kakutstha, ocean of compassion, treasure of virtues, dear to the learned, righteous, king of kings, true to his word, Dasharath's son, dark and peaceful in form, the delight of the world, the jewel of the Raghu clan, Raghav, the foe of Ravana."),
 ('27', """रामाय रामभद्राय रामचन्द्राय वेधसे।
रघुनाथाय नाथाय सीतायाः पतये नमः॥""",
  "Salutations to Ram, Rambhadra, Ramchandra, the creator, Raghunath, the Lord, the husband of Sita."),
 ('28', """श्रीराम राम रघुनन्दन राम राम
श्रीराम राम भरताग्रज राम राम।
श्रीराम राम रणकर्कश राम राम
श्रीराम राम शरणं भव राम राम॥""",
  "'Shri Ram, Ram, joy of the Raghus, Ram, Ram; Shri Ram, Ram, Bharat's elder brother, Ram, Ram; Shri Ram, Ram, unshakeable in battle, Ram, Ram; Shri Ram, Ram, be my refuge, Ram, Ram.'"),
 ('29', """श्रीरामचन्द्रचरणौ मनसा स्मरामि
श्रीरामचन्द्रचरणौ वचसा गृणामि।
श्रीरामचन्द्रचरणौ शिरसा नमामि
श्रीरामचन्द्रचरणौ शरणं प्रपद्ये॥""",
  "I remember Shri Ramchandra's feet in my mind, I praise them with my words, I bow to them with my head, and I take refuge in them."),
 ('30', """माता रामो मत्पिता रामचन्द्रः
स्वामी रामो मत्सखा रामचन्द्रः।
सर्वस्वं मे रामचन्द्रो दयालु-
र्नान्यं जाने नैव जाने न जाने॥""",
  "Ram is my mother and Ramchandra my father; Ram is my master and Ramchandra my friend. Kind Ramchandra is everything to me. I know no other, none at all."),
 ('31', """दक्षिणे लक्ष्मणो यस्य वामे तु जनकात्मजा।
पुरतो मारुतिर्यस्य तं वन्दे रघुनन्दनम्॥""",
  "I bow to the joy of the Raghus, with Lakshman on his right, Janaki on his left and Hanuman before him."),
 ('32', """लोकाभिरामं रणरङ्गधीरं
राजीवनेत्रं रघुवंशनाथम्।
कारुण्यरूपं करुणाकरं तं
श्रीरामचन्द्रं शरणं प्रपद्ये॥""",
  "I take refuge in Shri Ramchandra, the delight of the world, steady on the battlefield, lotus-eyed, lord of the Raghu line, compassion in human form, the giver of mercy."),
 ('33', """मनोजवं मारुततुल्यवेगं
जितेन्द्रियं बुद्धिमतां वरिष्ठम्।
वातात्मजं वानरयूथमुख्यं
श्रीरामदूतं शरणं प्रपद्ये॥""",
  "I take refuge in Shri Ram's messenger, swift as thought and fast as the wind, master of his senses, foremost among the wise, son of the wind god, leader of the monkey army."),
 ('34', """कूजन्तं रामरामेति मधुरं मधुराक्षरम्।
आरुह्य कविताशाखां वन्दे वाल्मीकिकोकिलम्॥""",
  "I bow to Valmiki, the cuckoo perched on the branch of poetry, singing the sweet syllables 'Ram, Ram'."),
 ('35', """आपदामपहर्तारं दातारं सर्वसम्पदाम्।
लोकाभिरामं श्रीरामं भूयो भूयो नमाम्यहम्॥""",
  "Again and again I bow to Shri Ram, who takes away misfortune, gives every blessing and delights the world."),
 ('36', """भर्जनं भवबीजानामर्जनं सुखसम्पदाम्।
तर्जनं यमदूतानां रामरामेति गर्जनम्॥""",
  "The roar of 'Ram, Ram' burns up the seeds of rebirth, gathers happiness and prosperity, and drives away the messengers of Yama."),
 ('37', """रामो राजमणिः सदा विजयते रामं रमेशं भजे
रामेणाभिहता निशाचरचमू रामाय तस्मै नमः।
रामान्नास्ति परायणं परतरं रामस्य दासोऽस्म्यहं
रामे चित्तलयः सदा भवतु मे भो राम मामुद्धर॥""",
  "Ram, jewel among kings, is always victorious; I worship Ram, the lord of Lakshmi. Ram destroyed the demon armies; salutations to that Ram. There is no refuge higher than Ram; I am Ram's servant. May my mind always rest in Ram. O Ram, lift me up."),
 ('38', """राम रामेति रामेति रमे रामे मनोरमे।
सहस्रनाम तत्तुल्यं रामनाम वरानने॥""",
  "Shiva says to Parvati: 'I find my joy in Ram, saying Ram, Ram, Ram. O lovely one, the single name Ram equals the thousand names.'"),
 ]),

dict(slug='bajrang-baan', title='Bajrang Baan', hi='बजरंग बाण', deity='Hanuman', kind='stuti', sanskrit=False,
 img='hanuman', days=['Tuesday', 'Saturday'], fest=['Hanuman Jayanti', 'Tuesday'],
 about="A prayer to Hanuman traditionally attributed to Goswami Tulsidas. Where the Hanuman Chalisa praises him, the Bajrang Baan, the arrow of Bajrangbali, is an urgent call for help: it recalls his deeds in Lanka and asks him, by Ram's name, to come at once and drive away fear and every kind of harm. It is usually recited on Tuesdays and Saturdays, after the Hanuman Chalisa. Printed versions differ slightly in wording and order; this follows the common Gita Press text.",
 stanzas=[
 ('Doha', """निश्चय प्रेम प्रतीति ते, बिनय करैं सनमान।
तेहि के कारज सकल शुभ, सिद्ध करैं हनुमान॥""",
  "Whoever prays with firm love, faith and respect, Hanuman makes all their good work succeed."),
 ('Chaupai 1–4', """जय हनुमंत संत हितकारी। सुन लीजै प्रभु अरज हमारी॥
जन के काज बिलंब न कीजै। आतुर दौरि महा सुख दीजै॥
जैसे कूदि सिंधु महिपारा। सुरसा बदन पैठि बिस्तारा॥
आगे जाय लंकिनी रोका। मारेहु लात गई सुरलोका॥""",
  "Victory to Hanuman, friend of the good. Lord, hear our plea. Do not delay your devotee's work; come running and bring great joy. Remember how you leapt across the ocean, how you entered Surasa's open mouth, and how, when Lankini blocked your way, one kick from you sent her to the heavens."),
 ('Chaupai 5–8', """जाय बिभीषन को सुख दीन्हा। सीता निरखि परमपद लीन्हा॥
बाग उजारि सिंधु महँ बोरा। अति आतुर जमकातर तोरा॥
अक्षय कुमार मारि संहारा। लूम लपेटि लंक को जारा॥
लाह समान लंक जरि गई। जय जय धुनि सुरपुर नभ भई॥""",
  "You comforted Vibhishan, and seeing Sita you reached the highest joy. You tore up the Ashok garden and threw it into the sea, and in a fury broke the demon guards, fierce as Yama. You slew Akshay Kumar, wrapped your burning tail around you and set Lanka alight. Lanka burned like lac, and cries of 'Victory!' filled the sky and the home of the gods."),
 ('Chaupai 9–12', """अब बिलंब केहि कारन स्वामी। कृपा करहु उर अंतरयामी॥
जय जय लखन प्रान के दाता। आतुर ह्वै दुख करहु निपाता॥
जै हनुमान जयति बलसागर। सुर समूह समरथ भटनागर॥
ॐ हनु हनु हनु हनुमंत हठीले। बैरिहि मारू बज्र की कीले॥""",
  "Why the delay now, Master? Be kind, you who know every heart. Victory to the one who gave Lakshman back his life: hurry and destroy my sorrow. Victory to Hanuman, ocean of strength, mightiest of the gods' champions. Om, strike, strike, strike, steadfast Hanuman; strike the enemy with your thunderbolt."),
 ('Chaupai 13–16', """गदा बज्र लै बैरिहिं मारो। महाराज प्रभु दास उबारो॥
ॐकार हुंकार महाप्रभु धावो। बज्र गदा हनु विलम्ब न लावो॥
ॐ ह्रीं ह्रीं ह्रीं हनुमंत कपीशा। ॐ हुं हुं हुं हनु अरिउरसीशा॥
सत्य होहु हरि सपथ पाइ कै। राम दूत धरू मारू धाइ कै॥""",
  "Take up your mace and thunderbolt and strike the enemy; great Lord, save your servant. With a roar of Om, great Lord, come running; strike with your mace without delay. Om hrim hrim hrim, Hanuman, king of the monkeys; Om hum hum hum, strike the enemy's heart and head. Keep the promise you made to Hari: messenger of Ram, run, seize and strike."),
 ('Chaupai 17–20', """जय जय जय हनुमंत अगाधा। दुख पावत जन केहि अपराधा॥
पूजा जप तप नेम अचारा। नहिं जानत हौं दास तुम्हारा॥
बन उपबन मग गिरि गृह माहीं। तुम्हरे बल हौं डरपत नाहीं॥
जय अंजनि कुमार बलवन्ता। शंकरसुवन बीर हनुमन्ता॥""",
  "Victory, victory, victory to Hanuman, whose depth no one can measure: for what fault does your devotee suffer? Worship, japa, austerity, vows and rituals: your servant knows none of them. In forest or garden, on the road, in the hills or at home, by your strength I am never afraid. Victory to Anjani's mighty son, Shankar's own, the brave Hanuman."),
 ('Chaupai 21–24', """बदन कराल काल-कुल-घालक। राम सहाय सदा प्रतिपालक॥
भूत, प्रेत, पिसाच निसाचर। अगिन बेताल काल मारी मर॥
इन्हें मारू, तोहि सपथ राम की। राखउ नाथ मरजाद नाम की॥
जनकसुता हरि दास कहावौ। ताकी सपथ बिलंब न लावौ॥""",
  "Your face is fearsome, you destroy the forces of death, you are Ram's helper and our constant protector. Ghosts, spirits, demons and night-wanderers, fire, vampires, death and plague: strike them down, I ask you by Ram's name. Lord, keep the honour of that name. You are called the servant of Sita and of Hari; by her name, do not delay."),
 ('Chaupai 25–28', """जै जै जै धुनि होत अकासा। सुमिरत होय दुसह दुख नासा॥
चरन पकरि, कर जोरि मनावौं। यहि औसर अब केहि गोहरावौं॥
उठु, उठु, चलु, तोहि राम दुहाई। पायँ परौं, कर जोरि मनाई॥
ॐ चं चं चं चं चपल चलंता। ॐ हनु हनु हनु हनु हनुमंता॥""",
  "Cries of 'Victory!' ring through the sky; remembering you ends even unbearable sorrow. I hold your feet and plead with folded hands: whom else can I call on at a time like this? Rise, rise, go, I call on you in Ram's name; I fall at your feet and beg with folded hands. Om cham cham cham cham, you move like lightning; Om hanu hanu hanu hanu, Hanuman."),
 ('Chaupai 29–32', """ॐ हं हं हाँक देत कपि चंचल। ॐ सं सं सहमि पराने खलदल॥
अपने जन को तुरत उबारौ। सुमिरत होय आनंद हमारौ॥
यह बजरंग-बाण जेहि मारै। ताहि कहौ फिरि कवन उबारै॥
पाठ करै बजरंग-बाण की। हनुमत रक्षा करै प्रान की॥""",
  "Om ham ham, the swift monkey gives his war cry; Om sam sam, the hosts of the wicked flee in terror. Rescue your devotee at once; remembering you fills us with joy. Whoever this arrow of Bajrangbali strikes, tell me, who can save them then? Whoever recites the Bajrang Baan, Hanuman protects their life."),
 ('Chaupai 33–34', """यह बजरंग बाण जो जापैं। तासों भूत-प्रेत सब कांपै॥
धूप देय जो जपै हमेसा। ताके तन नहिं रहै कलेसा॥""",
  "Ghosts and spirits tremble before anyone who chants this Bajrang Baan. Whoever offers incense and chants it regularly keeps every affliction away from the body."),
 ('Doha', """उर प्रतीति दृढ़, सरन ह्वै, पाठ करै धरि ध्यान।
बाधा सब हर, करैं सब काम सफल हनुमान॥""",
  "Whoever takes refuge with firm faith in the heart and recites this with full attention, Hanuman removes their every obstacle and makes all their work succeed."),
 ]),

dict(slug='navdurga-mantra', title='Navdurga Mantra (Nine Forms of Durga)', hi='नवदुर्गा मंत्र', deity='Durga', kind='mantra', sanskrit=True,
 img='durga', days=['Navratri'], fest=['Navratri', 'Durga Puja'],
 about="The nine forms of Durga worshipped one on each day of Navratri, from Shailputri on the first day to Siddhidatri on the ninth. The opening verse naming all nine comes from the Devi Kavach in the Durga Saptashati. Each form then has its own short dhyana shloka, recited on her day before the puja and aarti.",
 stanzas=[
 ('The nine names', """प्रथमं शैलपुत्री च द्वितीयं ब्रह्मचारिणी।
तृतीयं चन्द्रघण्टेति कूष्माण्डेति चतुर्थकम्॥
पञ्चमं स्कन्दमातेति षष्ठं कात्यायनीति च।
सप्तमं कालरात्रीति महागौरीति चाष्टमम्॥
नवमं सिद्धिदात्री च नवदुर्गाः प्रकीर्तिताः।
उक्तान्येतानि नामानि ब्रह्मणैव महात्मना॥""",
  "The first is Shailputri and the second Brahmacharini; the third is Chandraghanta and the fourth Kushmanda. The fifth is Skandamata, the sixth Katyayani, the seventh Kalaratri and the eighth Mahagauri. The ninth is Siddhidatri. These are the nine Durgas, named by the great Brahma himself."),
 ('Day 1 · Shailputri', """वन्दे वाञ्छितलाभाय चन्द्रार्धकृतशेखराम्।
वृषारूढां शूलधरां शैलपुत्रीं यशस्विनीम्॥""",
  "That my wishes may be fulfilled, I bow to glorious Shailputri, daughter of the mountain, who wears a half moon on her head, rides a bull and holds a trident."),
 ('Day 2 · Brahmacharini', """दधाना करपद्माभ्यामक्षमालाकमण्डलू।
देवी प्रसीदतु मयि ब्रह्मचारिण्यनुत्तमा॥""",
  "May the supreme goddess Brahmacharini, who holds a rosary and a water pot in her lotus hands, be pleased with me."),
 ('Day 3 · Chandraghanta', """पिण्डजप्रवरारूढा चण्डकोपास्त्रकैर्युता।
प्रसादं तनुते मह्यं चन्द्रघण्टेति विश्रुता॥""",
  "Riding a great lion and armed with fierce weapons, she who is known as Chandraghanta pours her grace on me."),
 ('Day 4 · Kushmanda', """सुरासम्पूर्णकलशं रुधिराप्लुतमेव च।
दधाना हस्तपद्माभ्यां कूष्माण्डा शुभदास्तु मे॥""",
  "Holding in her lotus hands one pot brimming with nectar and another filled with blood, may Kushmanda bring me good."),
 ('Day 5 · Skandamata', """सिंहासनगता नित्यं पद्माश्रितकरद्वया।
शुभदास्तु सदा देवी स्कन्दमाता यशस्विनी॥""",
  "Always seated on a lion throne, a lotus in each hand, may the glorious goddess Skandamata, mother of Kartikeya, always bring good."),
 ('Day 6 · Katyayani', """चन्द्रहासोज्ज्वलकरा शार्दूलवरवाहना।
कात्यायनी शुभं दद्याद्देवी दानवघातिनी॥""",
  "Her hand bright with the Chandrahas sword, riding a splendid tiger, may Katyayani, the goddess who slays demons, grant what is good."),
 ('Day 7 · Kalaratri', """एकवेणी जपाकर्णपूरा नग्ना खरास्थिता।
लम्बोष्ठी कर्णिकाकर्णी तैलाभ्यक्तशरीरिणी॥
वामपादोल्लसल्लोहलताकण्टकभूषणा।
वर्धन्मूर्धध्वजा कृष्णा कालरात्रिर्भयङ्करी॥""",
  "With a single braid, hibiscus flowers at her ears, unclothed and riding a donkey, with long lips, large earrings and her body anointed with oil; an iron ornament of thorns shining on her left foot, her banner raised high, dark in colour: Kalaratri is terrifying to all that is evil."),
 ('Day 8 · Mahagauri', """श्वेते वृषे समारूढा श्वेताम्बरधरा शुचिः।
महागौरी शुभं दद्यान्महादेवप्रमोददा॥""",
  "Riding a white bull, dressed in white and pure, may Mahagauri, who brings joy to Mahadev, grant what is good."),
 ('Day 9 · Siddhidatri', """सिद्धगन्धर्वयक्षाद्यैरसुरैरमरैरपि।
सेव्यमाना सदा भूयात् सिद्धिदा सिद्धिदायिनी॥""",
  "Served always by siddhas, gandharvas, yakshas, asuras and gods, may Siddhidatri, the giver of every accomplishment, grant us success."),
 ]),
]

# where each new page sits in the list, and what it links to
RELATED = {
 'shiv-tandav-stotram': ['shiv-panchakshar-stotram', 'om-jai-shiv-omkara', 'shiv-chalisa', 'lingashtakam', 'maha-mrityunjaya-mantra', 'karpur-gauram'],
 'lingashtakam': ['shiv-panchakshar-stotram', 'om-jai-shiv-omkara', 'shiv-tandav-stotram', 'shiv-chalisa', 'karpur-gauram', 'maha-mrityunjaya-mantra'],
 'ram-raksha-stotra': ['shri-ramchandra-kripalu', 'aarti-shri-ramayan-ji-ki', 'mangal-bhavan-amangal-hari', 'manojavam-marutatulyavegam', 'hanuman-chalisa', 'bajrang-baan'],
 'bajrang-baan': ['hanuman-chalisa', 'sankat-mochan-hanuman-ashtak', 'aarti-kije-hanuman-lala-ki', 'manojavam-marutatulyavegam', 'ram-raksha-stotra', 'sundar-kand-key-verses'],
 'navdurga-mantra': ['jai-ambe-gauri', 'ambe-tu-hai-jagdambe-kali', 'durga-chalisa', 'ya-devi-sarvabhuteshu', 'sarva-mangala-mangalye', 'kshama-prarthana'],
}
