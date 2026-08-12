# Zadanie rekrutacyjne — Junior Python & AI Developer

Contelizer Sp. z o.o. · 90 minut · szkielet gotowy, kod dopisujesz Ty

---

## O co chodzi

W `data/faq.json` masz 40 pytań i odpowiedzi z firmowego helpdesku IT. Twoim zadaniem jest zamienić to w **wyszukiwarkę semantyczną**: użytkownik wpisuje pytanie własnymi słowami, a system znajduje najbardziej pasujące wpisy — nawet jeśli nie użył ani jednego słowa z bazy.

To rdzeń tego, co robimy u nas w praktyce, odarty ze wszystkiego, co zajmuje czas, a niczego nie sprawdza. Nie ma tu trenowania modelu, nie ma GPU, nie ma kluczy API. Jest jedna decyzja projektowa, na której wszystko się opiera — i o niej niżej.

## Zanim włączysz stoper

Te dwie komendy **nie wchodzą w 90 minut**. Wykonaj je wcześniej, spokojnie:

```bash
pip install -r requirements.txt
python scripts/warmup.py      # pobiera model, ~90 MB
```

Jeśli `warmup.py` wypisze wymiar embeddingu, jesteś gotowy. Gdyby coś tu nie zadziałało — napisz, to problem po naszej stronie, nie po Twojej.

## Zakres — co jest wymagane

Implementujesz `FaqSearch` w `app/search.py` i domykasz endpoint w `app/main.py`.

1. **`FaqSearch(entries)`** — przygotowuje wpisy raz, przy starcie. Nie liczymy embeddingów bazy przy każdym zapytaniu.
2. **`search(query, top_k=3)`** — zwraca listę dopasowań posortowaną malejąco, każde jako `{"id", "question", "answer", "score"}`.
3. **`POST /search`** — cienka warstwa HTTP nad tym samym. Kształt odpowiedzi wybierasz sam, ale musi dać się z niej odczytać, że nic nie znaleziono.
4. **`pytest` przechodzi na zielono.** Testy są w `tests/test_search.py` i nie wolno ich zmieniać.

## Sedno zadania

W `data/probes.json` leży dwanaście zapytań. **Osiem ma odpowiedź w bazie** — dla nich oczekujemy właściwego wpisu na pierwszym miejscu. **Cztery nie mają** — helpdesk IT nie zajmuje się urlopem, żurkiem ani psami w biurze — i dla nich oczekujemy pustej listy.

I tu jest cała trudność. Wyszukiwarka semantyczna nie zwraca „nie wiem" sama z siebie: dla dowolnego pytania policzy podobieństwo do wszystkich czterdziestu wpisów, posortuje i grzecznie poda najlepszy. Zapytany o urlop system odpowie pewnym siebie akapitem o resecie hasła — i to jest dokładnie ten błąd, po którym takiego narzędzia nie da się wpuścić do firmy.

**Twoim zadaniem jest zdecydować, kiedy nie odpowiadać.** Test wymaga 10 z 12 trafień, w tym minimum 3 z 4 poprawnych odmów. Zapas jest celowy: nie chodzi o wyśrubowanie wyniku, tylko o to, żeby próg wynikał z danych, a nie z czucia.

Interesuje nas nie tyle sama liczba, ile **jak do niej doszedłeś**. W README opisz:

- jaki próg przyjąłeś i **skąd go wziąłeś** — zgadłeś, sprawdziłeś na próbkach, policzyłeś rozkład podobieństw?
- co się psuje, gdy jest za wysoki, a co gdy za niski, i który z tych dwóch błędów jest w tym zastosowaniu gorszy;
- dlaczego dobieranie progu na tym samym zbiorze, na którym Cię potem sprawdzamy, jest metodologicznie podejrzane — i co byś zrobił, mając realny projekt zamiast zadania na 90 minut.

Trzy akapity wystarczą. Nie chcemy eseju, chcemy zobaczyć rozumowanie.

## Jeśli zostanie Ci czas — wybierz jedno

Nie oczekujemy, że zdążysz. Jeśli jednak zostanie kwadrans, zrób **jedną** z tych rzeczy — i tylko jedną, wybraną świadomie:

- **A. Trafność.** Popraw jakość dopasowań: indeksowanie pytania i odpowiedzi razem, hybryda z prostym dopasowaniem słów kluczowych, cokolwiek — i pokaż na kilku przykładach, że jest lepiej niż było.
- **B. Wdrożenie.** Zadbaj, żeby to dało się uruchomić u kogoś innego: `Dockerfile`, cache embeddingów na dysku, żeby restart nie liczył wszystkiego od nowa, sensowne logi.
- **C. Odporność.** Doprowadź API do stanu, w którym nie da się go wywrócić: puste zapytanie, 5000 znaków, `top_k=0`, `top_k=999`, znaki spoza alfabetu. Plus testy na to.

W README napisz jednym zdaniem, którą ścieżkę wybrałeś i dlaczego. **Wybór jest częścią oceny** — chcemy wiedzieć, w którą stronę Cię ciągnie.

## Czas: 90 minut, liczone z gita

Umowa jest taka, że to zadanie zajmuje **maksymalnie 90 minut** i nie chcemy, żeby ktokolwiek siedział nad nim weekend. Żeby to było uczciwe wobec wszystkich:

1. Zrób **pierwszy commit od razu**, jeszcze przed napisaniem linijki kodu — sam szkielet, wiadomość `start`.
2. Pracuj.
3. Ostatni commit to `koniec`.

Różnica timestampów to Twoje 90 minut i tyle bierzemy pod uwagę. Jeśli przekroczysz — nic się nie stanie, po prostu napisz w README ile faktycznie zajęło. **Skrócenie prawdy jest tu jedynym prawdziwym błędem**, bo cała reszta jest kwestią gustu.

Nie zdążyłeś skończyć? Zostaw jak jest i dopisz w README, co byś zrobił dalej i w jakiej kolejności. Niedokończone zadanie z trafną listą priorytetów oceniamy wyżej niż dokończone bez pomysłu.

## AI — używaj, ale się przyznaj

Sami pracujemy z Claude'em i Gemini codziennie, więc zakaz byłby hipokryzją. Używaj czego chcesz. Prosimy tylko o jedną sekcję w README:

> **Gdzie pomogło AI, a gdzie się pomyliło**

Wypisz konkretnie: co wygenerowałeś, a co pisałeś sam, i **przynajmniej jedno miejsce, gdzie model podpowiedział coś złego i to wyłapałeś**. Jeśli nic takiego nie było — napisz, że nie było, ale zastanów się dwa razy, czy sprawdziłeś.

To dla nas ważniejsze niż połowa kodu. Junior, który wie, czego nie sprawdził, jest wart więcej niż junior z ładniejszym repo.

## Jak oddać

Publiczne repozytorium na GitHubie, link mailem. W README, poza tym co wyżej: jedna komenda, którą uruchamia się aplikację, i jedna, którą uruchamia się testy.

**Dwie rzeczy, na których ludzie się przewracają, więc mówimy wprost:** sprawdź, że link działa w trybie incognito (repo naprawdę publiczne), i przeczytaj maila przed wysłaniem, czy na pewno ten link tam jest.

## Czego nie oceniamy

Wyglądu. Nie ma frontendu i nie chcemy frontendu. Nie oceniamy też liczby commitów, długości README ani tego, czy użyłeś tego samego modelu co my — jeśli wolisz inny embedding, bierz inny i napisz dlaczego.

## Pytania

Jeśli coś jest niejasne — pytaj mailem, odpisujemy tego samego dnia. Pytanie zadane przed rozpoczęciem nie jest minusem. Milczące zgadywanie, co mieliśmy na myśli, bywa.

## Uruchomienie

Aplikacja:

```bash
uvicorn app.main:app --reload
```

Testy:

```bash
python -m pytest
```

## Odpowiedzi na pytania 

- jaki próg przyjąłeś i **skąd go wziąłeś** — zgadłeś, sprawdziłeś na próbkach, policzyłeś rozkład podobieństw?

Przyjąłem threshold 0.65. Wartość została dobrana na podstawie grid searchu przeprowadzonego na przygotowanych próbkach testowych. 
Pełne wyniki eksperymentu znajdują się w pliku all_thresholds.txt, natomiast najlepszy wynik został zapisany w threshold_tuning.json.


- co się psuje, gdy jest za wysoki, a co gdy za niski, i który z tych dwóch błędów jest w tym zastosowaniu gorszy;


Threshold określa minimalne podobieństwo cosine similarity między pytaniem użytkownika a wpisami FAQ. 
Zbyt wysoki próg zwiększa liczbę false negative - system odrzuca poprawne, ale nieidealne dopasowania. 
Zbyt niski zwiększa false positive - system zwraca odpowiedzi niezwiązane z pytaniem.

W tym przypadku gorszy jest false positive, ponieważ błędna, ale wiarygodnie brzmiąca odpowiedź może skłonić pracownika do wykonania niewłaściwego działania. 
Może to prowadzić nie tylko do straty czasu, ale też do kolejnych problemów wynikających z zastosowania błędnej instrukcji. 
Dlatego bezpieczniej jest czasem zwrócić „nie wiem” i skierować użytkownika do innego źródła informacji niż podać odpowiedź, do której system nie ma wystarczającego poziomu pewności.


- dlaczego dobieranie progu na tym samym zbiorze, na którym Cię potem sprawdzamy, jest metodologicznie podejrzane — i co byś zrobił, mając realny projekt zamiast zadania na 90 minut.

Dobieranie progu na tym samym zbiorze, na którym później oceniamy rozwiązanie, może prowadzić do overfittingu i zbyt optymistycznej oceny jakości. 
Nie mamy wtedy pewności, że dobrany threshold będzie działał równie dobrze na nowych danych.
W realnym projekcie rozdzieliłbym dane na zbiory train, validation i test. Zbiór validation służyłby do strojenia hiperparametrów, 
takich jak threshold, natomiast test zostałby użyty dopiero na końcu do niezależnej oceny finalnego rozwiązania.


- czy przygotowanie embeddingów powinno dziać się tutaj (startup)?

W tym projekcie przygotowanie embeddingów przy starcie aplikacji ma sens, ponieważ baza FAQ jest mała i stała. Dzięki temu nie liczymy embeddingów przy każdym zapytaniu, tylko raz podczas startupu.

Przy takim rozmiarze danych można też rozważyć zapis embeddingów do lokalnego pliku. W większym systemie z dużą i dynamiczną bazą lepszym rozwiązaniem byłaby baza wektorowa, np. Qdrant, która ułatwia szybkie wyszukiwanie i aktualizację danych.

- wybór zadania dodatkowego

Wybrałem opcję C metodą eliminacji. Opcja A miała w tym projekcie ograniczony sens, ponieważ na dostarczonym zbiorze udało się już osiągnąć 100% poprawnych odpowiedzi, a dalsze strojenie mogłoby prowadzić głównie do dopasowywania rozwiązania do małej liczby próbek. Opcja B jest wartościowa, ale przy tak małym projekcie część elementów wdrożeniowych byłaby na tym etapie nadmiarowa. Opcję C uznałem za najbardziej praktyczną, ponieważ można ją szybko zweryfikować testami, a jednocześnie realnie poprawia odporność API na błędne lub nietypowe dane wejściowe.


- gdzie pomogło AI, a gdzie się pomyliło

AI wykorzystałem głównie do konsultowania decyzji projektowych, review implementacji FaqSearch, przygotowania podejścia do strojenia thresholda, walidacji API oraz organizacji testów i commitów. Kod uruchamiałem i weryfikowałem lokalnie, a ostateczne decyzje podejmowałem na podstawie wyników testów i eksperymentów.

W kilku miejscach sugestie AI wymagały korekty. Przykładem była początkowa propozycja ograniczenia thresholda do zakresu `[0, 1]`, która kolidowała ze skryptem tuningowym wykorzystującym `-1` do wyłączenia filtrowania. Problem wykryłem podczas uruchamiania kodu i poprawiłem implementację.

AI wykorzystałem również do poprawiania formatowania i języka README, tak aby opisy decyzji projektowych były krótsze, bardziej czytelne i precyzyjne. Treść merytoryczna wynikała z mojej implementacji i wyników eksperymentów, a model pomagał głównie w jej uporządkowaniu i redakcji.