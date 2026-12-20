# -*- coding: utf-8 -*-
"""Search tuning for pages that show up in Google but sit below page 1 (Dec 2026).

TITLES and DESCS override the default <title> and meta description.
H1 overrides the page heading. SHORT is a one-paragraph summary shown under the intro.
MORE is a short reading section (when it is sung, word meanings, common questions) shown after the verses.
Text is written for people, in plain English, with respectful names as used at home.
"""

TITLES = {
 'aarti-shri-sai-guruvar-ki': 'Aarti Shri Sai Guruvar Ki Lyrics in Hindi & English, with Meaning',
 'shani-chalisa': 'Shani Chalisa Lyrics in Hindi & English, with Meaning',
 'mangal-bhavan-amangal-hari': 'Mangal Bhavan Amangal Hari Lyrics in English & Hindi, with Meaning',
 'kshama-prarthana': 'Kshama Prarthana Lyrics in English & Hindi, with Meaning',
 'jai-lakshmi-ramana': 'Om Jai Lakshmi Ramana Lyrics (Satyanarayan Aarti) with Meaning',
 'durga-chalisa': 'Durga Chalisa Lyrics in Hindi & English, with Meaning',
 'jai-saraswati-mata': 'Saraswati Mata Aarti Lyrics in English & Hindi | Jai Saraswati Mata',
 'ya-kundendu-saraswati-vandana': 'Ya Kundendu Lyrics in English & Hindi | Saraswati Vandana Meaning',
}

DESCS = {
 'aarti-shri-sai-guruvar-ki': 'Full lyrics of Aarti Shri Sai Guruvar Ki, the Thursday aarti of Sai Baba of Shirdi, in Hindi with easy Roman (English) transliteration and the meaning of every line.',
 'shani-chalisa': 'Complete Shri Shani Chalisa (Jai Ganesh Girija Suvan) in Hindi with English transliteration and the meaning of every verse. Recited to Shani Dev on Saturdays and during Sade Sati.',
 'mangal-bhavan-amangal-hari': 'Mangal Bhavan Amangal Hari lyrics in Hindi and English with word-by-word meaning. The famous chaupai from the Bal Kand of Tulsidas\'s Ramcharitmanas, sung with Ram Siya Ram.',
 'kshama-prarthana': 'Kshama Prarthana lyrics in Sanskrit with English transliteration and meaning: the prayer for forgiveness said at the end of every puja, beginning Avahanam na janami.',
 'jai-lakshmi-ramana': 'Om Jai Lakshmi Ramana (also Jai Laxmi Ramna), the Satyanarayan aarti sung after the Satyanarayan Katha, in Hindi with English transliteration and the meaning of every verse.',
 'durga-chalisa': 'Complete Shri Durga Chalisa (Namo Namo Durge Sukh Karni) in Hindi with English transliteration and the meaning of every verse. Recited in Navratri, on Tuesdays and Fridays.',
 'jai-saraswati-mata': 'Jai Saraswati Mata aarti lyrics in English (Roman) and Hindi, with the meaning of every line. Sung on Vasant Panchami, before exams and at the start of schooling.',
 'ya-kundendu-saraswati-vandana': 'Ya Kundendu Tushara Hara Dhavala lyrics in English and Sanskrit, with word-by-word meaning. The Saraswati Vandana sung at school assemblies and before music and study.',
}

H1 = {
 'jai-saraswati-mata': 'Jai Saraswati Mata Aarti',
}

SHORT = {
 'aarti-shri-sai-guruvar-ki': 'In short: this is the Thursday aarti of Sai Baba of Shirdi. It praises Sai as the Guru whose grace removes fear and sorrow, speaks of his udi and of devotees of every faith who came to him, and ends with the poet\'s signature, Saidas.',
 'shani-chalisa': 'In short: forty verses to Shani Dev, son of Surya Dev. The chalisa opens by saluting Ganeshji, describes Shani Dev\'s form and his ten names, then tells how his influence touched Shri Ram, Ravana, King Vikramaditya, Harishchandra, Nala and the Pandavas.',
 'mangal-bhavan-amangal-hari': 'In short: two lines from the Bal Kand of the Ramcharitmanas. They describe the child Shri Ram, playing in King Dasharatha\'s courtyard, as the home of everything auspicious and the remover of everything inauspicious, and ask him to be moved to mercy.',
 'kshama-prarthana': 'In short: two Sanskrit verses said at the very end of a puja. The worshipper admits not knowing the proper way to invite, worship or bid farewell to the deity, and asks that whatever was offered be accepted as complete.',
 'jai-lakshmi-ramana': 'In short: the aarti of Satyanarayan Bhagwan, sung when the Satyanarayan Katha ends. Its verses recall the people of the katha, from the poor Brahmin and the woodcutter to King Chandrachud and the merchant who forgot his vow.',
 'durga-chalisa': 'In short: forty verses to Durga Mata, beginning Namo namo Durge sukh karni and signed by the poet Devidas. It praises her as the power behind all of creation, names her many forms, and asks her to protect the devotee and remove every hardship.',
 'jai-saraswati-mata': 'In short: the best known aarti of Saraswati Mata, goddess of learning, music and speech. It pictures her on a lotus, riding a swan, holding the veena and a rosary, and asks her to remove ignorance and fill the world with knowledge.',
 'ya-kundendu-saraswati-vandana': 'In short: a Sanskrit verse to Saraswati Mata, sung as the Saraswati Vandana in schools. It pictures her white as jasmine, the moon and snow, dressed in white, holding the veena and seated on a white lotus, and asks her to remove all dullness of mind.',
}

def _sec(title, parts):
    body = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in parts)
    return f'<section class="prose seo-more" style="padding:30px 0 6px;max-width:720px"><h2 style="font-size:30px;letter-spacing:-.02em;margin-bottom:4px">{title}</h2>{body}</section>'

MORE = {
 'aarti-shri-sai-guruvar-ki': _sec('About this aarti', [
  ('When is it sung?', 'On Thursdays (Guruvar), the day kept for the Guru, and on Guru Purnima. Many families sing it at the evening aarti after lighting a lamp before Sai Baba\'s picture, and it is sung in Sai mandirs across North India.'),
  ('Is it one of the Shirdi temple aartis?', 'No. The Shirdi temple sings four aartis a day, mostly in Marathi: Kakad, Madhyan, Dhoop and Shej. Aarti Shri Sai Guruvar Ki is a Hindi aarti sung mainly in homes and Sai mandirs outside Maharashtra.'),
  ('Other spellings', 'You may also see it written as Aarti Sai Guruvar Ki, Sai Guruvar Ki Aarti or Sai Baba Thursday aarti. The Roman lines under each Hindi line are the English lyrics; tap Roman above to show only those.'),
 ]),
 'shani-chalisa': _sec('About this chalisa', [
  ('When is it recited?', 'On Saturdays, the day of Shani Dev, and on Shani Jayanti and Shani Amavasya. Many people recite it every Saturday during Sade Sati or Shani dhaiya, often at a Shani or Hanuman mandir, after lighting a lamp of mustard oil.'),
  ('How do I recite it?', 'Light a lamp and read the opening doha, the chaupais and the closing doha without hurrying. Reading the meaning once helps the words stay with you. Many people follow it with the aarti <a href="/aarti/jai-jai-shri-shanidev">Jai Jai Shri Shanidev</a>.'),
  ('Other names', 'It is also searched as Shri Shani Chalisa, Shani Dev Chalisa or Shanidev Chalisa. This version begins Jai Ganesh Girija suvan and is signed by the poet Ram Sundar.'),
 ]),
 'mangal-bhavan-amangal-hari': _sec('Meaning, word by word', [
  ('Mangal bhavan amangal hari', '<i>Mangal bhavan</i>: the home of all that is auspicious. <i>Amangal hari</i>: the one who takes away all that is inauspicious.'),
  ('Dravau so Dasarath ajir bihari', '<i>Dravau</i>: may he melt with compassion. <i>Dasarath ajir bihari</i>: the one who plays in Dasharatha\'s courtyard, that is, the child Shri Ram.'),
  ('Why do singers add Ram Siya Ram?', 'In the popular bhajan, singers repeat the refrain Ram Siya Ram, Siya Ram, jai jai Ram between lines and add other verses from the Ramcharitmanas. The chaupai itself is only these two lines.'),
  ('When is it sung?', 'At the start of a Ramayan path or Sundar Kand reading, on Ram Navami, and as a short daily prayer to Shri Ram.'),
 ]),
 'kshama-prarthana': _sec('About this prayer', [
  ('When is it said?', 'At the close of any puja, havan or path, usually after the aarti. It is often the last prayer before the puja ends and prasad is shared.'),
  ('What does it ask?', 'Forgiveness for whatever was done imperfectly. The first verse says: I do not know how to invite you, how to worship you or how to bid you farewell. The second asks that worship lacking in mantra, ritual or devotion still be made complete.'),
  ('Other spellings', 'Also written Kshama Prarthna, Kshama Yachna or by its first words, Avahanam na janami. The Roman lines under the Sanskrit are the English lyrics.'),
 ]),
 'jai-lakshmi-ramana': _sec('About this aarti', [
  ('When is it sung?', 'When the Satyanarayan Katha ends, usually on Purnima, and at house-warmings, weddings, birthdays and other happy occasions. The whole family stands, the lamp is waved before Satyanarayan Bhagwan, and prasad is shared afterwards.'),
  ('Who is Lakshmi Ramana?', '<i>Lakshmi Ramana</i> means the beloved of Lakshmi Mata, a name for Bhagwan Vishnu. Satyanarayan, the Lord of Truth, is Bhagwan Vishnu in the form worshipped in the katha.'),
  ('Other spellings', 'Also written Om Jai Laxmi Ramna, Jai Lakshmi Ramna or Satyanarayan ji ki aarti. The Roman lines under each Hindi line are the English lyrics.'),
 ]),
 'durga-chalisa': _sec('About this chalisa', [
  ('When is it recited?', 'Every day of both Navratris, on Tuesdays and Fridays, during Durga Puja, and whenever someone seeks strength or protection. Many people read it after lighting a lamp before Durga Mata\'s picture.'),
  ('Durga Chalisa and aarti', 'The chalisa is usually followed by an aarti of the Mother: <a href="/aarti/jai-ambe-gauri">Jai Ambe Gauri</a> in North India, or <a href="/aarti/ambe-tu-hai-jagdambe-kali">Ambe Tu Hai Jagdambe Kali</a>.'),
  ('Other names', 'Also searched as Shri Durga Chalisa, Maa Durga Chalisa or Durga Mata Chalisa. This is the standard text beginning Namo namo Durge sukh karni. The Roman lines under each Hindi line are the English lyrics.'),
 ]),
 'jai-saraswati-mata': _sec('About this aarti', [
  ('When is it sung?', 'On Vasant Panchami, before exams, at the start of a child\'s schooling and on Thursdays. Many schools sing it in the morning assembly along with the Saraswati Vandana <a href="/aarti/ya-kundendu-saraswati-vandana">Ya Kundendu</a>.'),
  ('Saraswati aarti lyrics in English', 'The Roman lines under each Hindi line are the English lyrics, written so they can be sung correctly. Tap Roman above to show only those, or Meaning to read the translation.'),
  ('Other names', 'Also called Saraswati Mata ki Aarti, Om Jai Saraswati Mata or Saraswati aarti. It begins Jai Saraswati Mata, maiya jai Saraswati Mata.'),
 ]),
 'ya-kundendu-saraswati-vandana': _sec('Meaning, word by word', [
  ('Ya kundendu tushara hara dhavala', '<i>Kunda</i>: jasmine. <i>Indu</i>: the moon. <i>Tushara</i>: snow. <i>Hara</i>: a necklace. <i>Dhavala</i>: white. She who is as white as these.'),
  ('Ya shubhra vastravrita', 'She who is dressed in pure white.'),
  ('Ya veena varadanda mandita kara', 'She whose hands are graced by the veena.'),
  ('Ya shveta padmasana', 'She who sits on a white lotus.'),
  ('Ya Brahma Achyuta Shankara prabhritibhir devaih sada vandita', 'She who is always worshipped by Brahma, Bhagwan Vishnu (Achyuta), Shivji (Shankara) and the other gods.'),
  ('Sa mam patu Saraswati Bhagavati nihshesha jadyapaha', 'May that Saraswati Mata protect me, she who removes all dullness of mind.'),
  ('When is it sung?', 'In school assemblies across India, on Vasant Panchami, and before study, music and dance. It is often sung with the aarti <a href="/aarti/jai-saraswati-mata">Jai Saraswati Mata</a>.'),
 ]),
}
