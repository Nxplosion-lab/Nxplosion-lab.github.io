#!/usr/bin/env python3
"""PH 2.5.45 (08-12-2026): política de privacidad y normas, al día con la revisión de Kardashian.
- K6 (Mr. J: 16+): «no dirigida a menores de 16 años» (apartado 11, bloques 38 y 39).
- K7: AdMob y Google Play como responsables independientes (apartado 10, primera frase del bloque 36).
- K8: base legal de Crashlytics (apartado 6, al final del bloque 24).
- K13: los mensajes de PSN, marcados como solo fuera de Google Play (apartado 3, bloques 8 y 9).
- K10/K11 (normas): el motivo se da si se pide, y contacto para contenido ilegal y aviso del filtro automático.
Bloques contados como <p>, <li> y <h2> en orden. Uso: python3 herramientas/privacidad_v2545.py && python3 herramientas/generar_web.py
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TX = os.path.join(HERE, 'web', 'textos')
PAT = re.compile(r'<(p|li|h2)>(.*?)</\1>', re.S)
RPAT = re.compile(r'<(p|li|h2|h3)>(.*?)</\1>', re.S)
NOSPACE = {'ja', 'zh-Hans', 'zh-Hant'}

T = {
'es': dict(date="Última actualización: 8 de diciembre de 2026",
  p36="Usamos Google (Firebase, Cloud Functions, Cloud Messaging y Crashlytics) como encargado del tratamiento. En la publicidad (AdMob) y en las compras (Google Play), Google actúa como responsable independiente, con su propia política de privacidad.",
  age="Platinum Hunter no está dirigida a menores de 16 años.",
  p39="Las funciones de comunidad (ranking, copia en la nube, consejos y reseñas) guardan datos en nuestro servidor, y la publicidad puede ser personalizada si la aceptas. Si sabemos que alguien menor de 16 años usa la app, borramos sus datos del servidor.",
  crash="Base legal: nuestro interés legítimo en arreglar los errores; puedes oponerte escribiéndonos.",
  tag8="(solo en las versiones instaladas fuera de Google Play)", tag9="(la bandeja de mensajes, solo fuera de Google Play)",
  r9="Si lo pides, te diremos el motivo y una persona lo revisará.",
  r11="Si ves contenido ilegal, denúncialo en la app o escríbenos con el enlace o el nombre del juego y el motivo. Atendemos en español e inglés. Un filtro automático de palabras puede ocultar un texto al publicarlo; si lo pides, lo revisa una persona."),
'es-419': dict(date="Última actualización: 8 de diciembre de 2026",
  p36="Usamos a Google (Firebase, Cloud Functions, Cloud Messaging y Crashlytics) como encargado del tratamiento. En la publicidad (AdMob) y en las compras (Google Play), Google actúa como responsable independiente, con su propia política de privacidad.",
  age="Platinum Hunter no está dirigida a menores de 16 años.",
  p39="Las funciones de comunidad (ranking, copia en la nube, consejos y reseñas) guardan datos en nuestro servidor, y la publicidad puede ser personalizada si la aceptas. Si sabemos que alguien menor de 16 años usa la app, borramos sus datos del servidor.",
  crash="Base legal: nuestro interés legítimo en corregir los errores; puedes oponerte escribiéndonos.",
  tag8="(solo en las versiones instaladas fuera de Google Play)", tag9="(la bandeja de mensajes, solo fuera de Google Play)",
  r9="Si lo pides, te diremos el motivo y una persona lo revisará.",
  r11="Si ves contenido ilegal, denúncialo en la app o escríbenos con el enlace o el nombre del juego y el motivo. Atendemos en español e inglés. Un filtro automático de palabras puede ocultar un texto al publicarlo; si lo pides, lo revisa una persona."),
'en': dict(date="Last updated: 8 December 2026",
  p36="We use Google (Firebase, Cloud Functions, Cloud Messaging and Crashlytics) as a data processor. For advertising (AdMob) and purchases (Google Play), Google acts as an independent controller, with its own privacy policy.",
  age="Platinum Hunter is not directed at anyone under 16.",
  p39="The community features (ranking, cloud backup, tips and reviews) store data on our server, and ads may be personalised if you accept them. If we learn that someone under 16 is using the app, we delete their data from the server.",
  crash="Legal basis: our legitimate interest in fixing bugs; you can object by writing to us.",
  tag8="(only in versions installed outside Google Play)", tag9="(the message inbox, only outside Google Play)",
  r9="If you ask, we'll tell you why and a person will review it.",
  r11="If you see illegal content, report it in the app or write to us with the link or the game's name and the reason. We answer in Spanish and English. An automatic word filter may hide a text when it's posted; if you ask, a person reviews it."),
'fr': dict(date="Dernière mise à jour : 8 décembre 2026",
  p36="Nous faisons appel à Google (Firebase, Cloud Functions, Cloud Messaging et Crashlytics) en tant que sous-traitant. Pour la publicité (AdMob) et les achats (Google Play), Google agit en tant que responsable de traitement indépendant, avec sa propre politique de confidentialité.",
  age="Platinum Hunter ne s'adresse pas aux personnes de moins de 16 ans.",
  p39="Les fonctions communautaires (classement, sauvegarde cloud, astuces et critiques) enregistrent des données sur notre serveur, et la publicité peut être personnalisée si tu l'acceptes. Si nous apprenons qu'une personne de moins de 16 ans utilise l'app, nous supprimons ses données du serveur.",
  crash="Base légale : notre intérêt légitime à corriger les erreurs ; tu peux t'y opposer en nous écrivant.",
  tag8="(uniquement dans les versions installées en dehors de Google Play)", tag9="(la boîte de réception, uniquement en dehors de Google Play)",
  r9="Si tu le demandes, nous t'indiquerons le motif et une personne réexaminera la décision.",
  r11="Si tu vois un contenu illégal, signale-le dans l'app ou écris-nous avec le lien ou le nom du jeu et le motif. Nous répondons en espagnol et en anglais. Un filtre automatique de mots peut masquer un texte au moment de sa publication ; si tu le demandes, une personne le réexamine."),
'de': dict(date="Zuletzt aktualisiert: 8. Dezember 2026",
  p36="Wir setzen Google (Firebase, Cloud Functions, Cloud Messaging und Crashlytics) als Auftragsverarbeiter ein. Bei der Werbung (AdMob) und bei Käufen (Google Play) handelt Google als eigenständiger Verantwortlicher mit eigener Datenschutzerklärung.",
  age="Platinum Hunter richtet sich nicht an Personen unter 16 Jahren.",
  p39="Die Community-Funktionen (Ranking, Cloud-Sicherung, Tipps und Rezensionen) speichern Daten auf unserem Server, und die Werbung kann personalisiert sein, wenn du zustimmst. Wenn wir erfahren, dass jemand unter 16 die App nutzt, löschen wir seine Daten vom Server.",
  crash="Rechtsgrundlage: unser berechtigtes Interesse, Fehler zu beheben; du kannst widersprechen, indem du uns schreibst.",
  tag8="(nur in Versionen, die außerhalb von Google Play installiert wurden)", tag9="(der Nachrichteneingang nur außerhalb von Google Play)",
  r9="Auf Nachfrage nennen wir dir den Grund und ein Mensch prüft es.",
  r11="Wenn du illegale Inhalte siehst, melde sie in der App oder schreib uns mit dem Link oder dem Namen des Spiels und dem Grund. Wir antworten auf Spanisch und Englisch. Ein automatischer Wortfilter kann einen Text beim Veröffentlichen ausblenden; auf Nachfrage prüft ihn ein Mensch."),
'it': dict(date="Ultimo aggiornamento: 8 dicembre 2026",
  p36="Utilizziamo Google (Firebase, Cloud Functions, Cloud Messaging e Crashlytics) come responsabile del trattamento. Per la pubblicità (AdMob) e gli acquisti (Google Play), Google agisce come titolare autonomo del trattamento, con la propria informativa sulla privacy.",
  age="Platinum Hunter non è rivolta a chi ha meno di 16 anni.",
  p39="Le funzioni della community (classifica, backup nel cloud, consigli e recensioni) salvano dati sul nostro server, e la pubblicità può essere personalizzata se la accetti. Se veniamo a sapere che qualcuno con meno di 16 anni usa l'app, eliminiamo i suoi dati dal server.",
  crash="Base giuridica: il nostro legittimo interesse a correggere gli errori; puoi opporti scrivendoci.",
  tag8="(solo nelle versioni installate al di fuori di Google Play)", tag9="(la casella dei messaggi, solo al di fuori di Google Play)",
  r9="Se lo chiedi, ti diremo il motivo e una persona lo riesaminerà.",
  r11="Se vedi contenuti illegali, segnalali nell'app o scrivici con il link o il nome del gioco e il motivo. Rispondiamo in spagnolo e in inglese. Un filtro automatico di parole può nascondere un testo quando viene pubblicato; se lo chiedi, lo riesamina una persona."),
'pt-PT': dict(date="Última atualização: 8 de dezembro de 2026",
  p36="Utilizamos a Google (Firebase, Cloud Functions, Cloud Messaging e Crashlytics) como subcontratante. Na publicidade (AdMob) e nas compras (Google Play), a Google atua como responsável pelo tratamento independente, com a sua própria política de privacidade.",
  age="O Platinum Hunter não se destina a menores de 16 anos.",
  p39="As funções da comunidade (ranking, cópia na nuvem, dicas e análises) guardam dados no nosso servidor, e a publicidade pode ser personalizada se a aceitares. Se soubermos que alguém com menos de 16 anos usa a app, apagamos os seus dados do servidor.",
  crash="Fundamento jurídico: o nosso interesse legítimo em corrigir os erros; podes opor-te escrevendo-nos.",
  tag8="(apenas nas versões instaladas fora do Google Play)", tag9="(a caixa de mensagens, apenas fora do Google Play)",
  r9="Se pedires, dir-te-emos o motivo e uma pessoa irá revê-lo.",
  r11="Se vires conteúdo ilegal, denuncia-o na app ou escreve-nos com a ligação ou o nome do jogo e o motivo. Respondemos em espanhol e em inglês. Um filtro automático de palavras pode ocultar um texto ao ser publicado; se pedires, uma pessoa revê-o."),
'pt-BR': dict(date="Última atualização: 8 de dezembro de 2026",
  p36="Usamos o Google (Firebase, Cloud Functions, Cloud Messaging e Crashlytics) como operador no tratamento de dados. Na publicidade (AdMob) e nas compras (Google Play), o Google atua como controlador independente, com sua própria política de privacidade.",
  age="O Platinum Hunter não é destinado a menores de 16 anos.",
  p39="Os recursos da comunidade (ranking, backup na nuvem, dicas e análises) guardam dados no nosso servidor, e a publicidade pode ser personalizada se você aceitar. Se soubermos que alguém com menos de 16 anos usa o app, apagamos os dados dessa pessoa do servidor.",
  crash="Base legal: nosso legítimo interesse em corrigir os erros; você pode se opor escrevendo para nós.",
  tag8="(somente nas versões instaladas fora do Google Play)", tag9="(a caixa de mensagens, somente fora do Google Play)",
  r9="Se você pedir, informaremos o motivo e uma pessoa vai revisar.",
  r11="Se você vir conteúdo ilegal, denuncie no app ou escreva para nós com o link ou o nome do jogo e o motivo. Atendemos em espanhol e inglês. Um filtro automático de palavras pode ocultar um texto ao ser publicado; se você pedir, uma pessoa revisa."),
'nl': dict(date="Laatst bijgewerkt: 8 december 2026",
  p36="Wij maken gebruik van Google (Firebase, Cloud Functions, Cloud Messaging en Crashlytics) als verwerker. Voor advertenties (AdMob) en aankopen (Google Play) treedt Google op als zelfstandige verwerkingsverantwoordelijke, met een eigen privacybeleid.",
  age="Platinum Hunter is niet bedoeld voor mensen jonger dan 16 jaar.",
  p39="De communityfuncties (ranking, cloudback-up, tips en reviews) slaan gegevens op onze server op, en advertenties kunnen gepersonaliseerd zijn als je daarmee instemt. Als we merken dat iemand jonger dan 16 de app gebruikt, verwijderen we zijn gegevens van de server.",
  crash="Rechtsgrond: ons gerechtvaardigd belang om fouten te verhelpen; je kunt bezwaar maken door ons te schrijven.",
  tag8="(alleen in versies die buiten Google Play zijn geïnstalleerd)", tag9="(de berichteninbox alleen buiten Google Play)",
  r9="Als je erom vraagt, vertellen we je waarom en bekijkt een mens het opnieuw.",
  r11="Zie je illegale content, meld die dan in de app of schrijf ons met de link of de naam van de game en de reden. We antwoorden in het Spaans en het Engels. Een automatisch woordfilter kan een tekst bij het plaatsen verbergen; als je erom vraagt, bekijkt een mens hem."),
'pl': dict(date="Ostatnia aktualizacja: 8 grudnia 2026 r.",
  p36="Korzystamy z usług Google (Firebase, Cloud Functions, Cloud Messaging i Crashlytics) jako podmiotu przetwarzającego. W reklamach (AdMob) i zakupach (Google Play) Google działa jako niezależny administrator, z własną polityką prywatności.",
  age="Platinum Hunter nie jest przeznaczona dla osób poniżej 16 lat.",
  p39="Funkcje społeczności (ranking, kopia w chmurze, porady i recenzje) zapisują dane na naszym serwerze, a reklamy mogą być spersonalizowane, jeśli się na to zgodzisz. Jeśli dowiemy się, że z aplikacji korzysta ktoś poniżej 16 lat, usuniemy jego dane z serwera.",
  crash="Podstawa prawna: nasz prawnie uzasadniony interes w naprawianiu błędów; możesz się sprzeciwić, pisząc do nas.",
  tag8="(tylko w wersjach zainstalowanych spoza Google Play)", tag9="(skrzynka wiadomości tylko poza Google Play)",
  r9="Na prośbę podamy ci powód, a decyzję sprawdzi człowiek.",
  r11="Jeśli widzisz nielegalne treści, zgłoś je w aplikacji albo napisz do nas, podając link lub nazwę gry i powód. Odpowiadamy po hiszpańsku i angielsku. Automatyczny filtr słów może ukryć tekst przy publikacji; na prośbę sprawdzi go człowiek."),
'ru': dict(date="Последнее обновление: 8 декабря 2026 г.",
  p36="Мы используем Google (Firebase, Cloud Functions, Cloud Messaging и Crashlytics) в качестве обработчика данных. В рекламе (AdMob) и покупках (Google Play) Google действует как самостоятельный оператор данных со своей политикой конфиденциальности.",
  age="Platinum Hunter не предназначено для лиц младше 16 лет.",
  p39="Функции сообщества (рейтинг, облачная копия, советы и отзывы) хранят данные на нашем сервере, а реклама может быть персонализированной, если ты на это согласишься. Если мы узнаем, что приложением пользуется кто-то младше 16 лет, мы удалим его данные с сервера.",
  crash="Правовое основание: наш законный интерес в исправлении ошибок; ты можешь возразить, написав нам.",
  tag8="(только в версиях, установленных не из Google Play)", tag9="(входящие сообщения — только вне Google Play)",
  r9="Если попросишь, мы назовём причину, и решение проверит человек.",
  r11="Если видишь незаконный контент, пожалуйся на него в приложении или напиши нам со ссылкой или названием игры и причиной. Мы отвечаем на испанском и английском. Автоматический фильтр слов может скрыть текст при публикации; если попросишь, его проверит человек."),
'uk': dict(date="Останнє оновлення: 8 грудня 2026 р.",
  p36="Ми використовуємо Google (Firebase, Cloud Functions, Cloud Messaging і Crashlytics) як розпорядника даних. У рекламі (AdMob) і покупках (Google Play) Google діє як самостійний володілець даних із власною політикою конфіденційності.",
  age="Platinum Hunter не призначений для осіб молодше 16 років.",
  p39="Функції спільноти (рейтинг, хмарна копія, поради й відгуки) зберігають дані на нашому сервері, а реклама може бути персоналізованою, якщо ти на це погодишся. Якщо ми дізнаємося, що застосунком користується хтось молодший за 16 років, ми видалимо його дані із сервера.",
  crash="Правова підстава: наш законний інтерес у виправленні помилок; ти можеш заперечити, написавши нам.",
  tag8="(лише у версіях, встановлених не з Google Play)", tag9="(вхідні повідомлення — лише поза Google Play)",
  r9="Якщо попросиш, ми назвемо причину, і рішення перевірить людина.",
  r11="Якщо бачиш незаконний вміст, поскаржся на нього в застосунку або напиши нам із посиланням чи назвою гри та причиною. Ми відповідаємо іспанською та англійською. Автоматичний фільтр слів може приховати текст під час публікації; якщо попросиш, його перевірить людина."),
'tr': dict(date="Son güncelleme: 8 Aralık 2026",
  p36="Google'ı (Firebase, Cloud Functions, Cloud Messaging ve Crashlytics) veri işleyen olarak kullanıyoruz. Reklamlarda (AdMob) ve satın almalarda (Google Play) Google, kendi gizlilik politikasıyla bağımsız veri sorumlusu olarak hareket eder.",
  age="Platinum Hunter 16 yaşından küçüklere yönelik değildir.",
  p39="Topluluk özellikleri (sıralama, bulut yedeği, ipuçları ve incelemeler) sunucumuzda veri saklar ve kabul edersen reklamlar kişiselleştirilebilir. 16 yaşından küçük birinin uygulamayı kullandığını öğrenirsek, verilerini sunucudan sileriz.",
  crash="Hukuki dayanak: hataları düzeltmedeki meşru menfaatimiz; bize yazarak itiraz edebilirsin.",
  tag8="(yalnızca Google Play dışından yüklenen sürümlerde)", tag9="(mesaj kutusu yalnızca Google Play dışında)",
  r9="İstersen nedenini söyleriz ve bir kişi yeniden inceler.",
  r11="Yasa dışı içerik görürsen uygulamada şikâyet et ya da bağlantıyı veya oyunun adını ve nedenini yazarak bize ulaş. İspanyolca ve İngilizce yanıt veriyoruz. Otomatik bir kelime filtresi bir metni yayınlanırken gizleyebilir; istersen bir kişi inceler."),
'ja': dict(date="最終更新日：2026年12月8日",
  p36="当社はGoogle（Firebase、Cloud Functions、Cloud Messaging、Crashlytics）を処理者として利用しています。広告（AdMob）と購入（Google Play）については、Googleは独自のプライバシーポリシーを持つ独立した管理者として行動します。",
  age="Platinum Hunterは16歳未満の方を対象としていません。",
  p39="コミュニティ機能（ランキング、クラウドバックアップ、ヒント、レビュー）は当社のサーバーにデータを保存し、同意した場合は広告がパーソナライズされることがあります。16歳未満の方がアプリを利用していると分かった場合、サーバーからそのデータを削除します。",
  crash="法的根拠：不具合を修正するという当社の正当な利益です。当社に連絡して異議を申し立てることができます。",
  tag8="（Google Play以外からインストールしたバージョンのみ）", tag9="（メッセージ受信箱はGoogle Play以外のみ）",
  r9="ご希望があれば理由をお伝えし、担当者が見直します。",
  r11="違法なコンテンツを見つけた場合は、アプリで報告するか、リンクまたはゲーム名と理由を添えて当社にご連絡ください。スペイン語と英語で対応します。自動の単語フィルターにより投稿時にテキストが非表示になることがあります。ご希望があれば担当者が確認します。"),
'ko': dict(date="최종 업데이트: 2026년 12월 8일",
  p36="당사는 Google(Firebase, Cloud Functions, Cloud Messaging, Crashlytics)을 프로세서로 이용합니다. 광고(AdMob)와 구매(Google Play)에서는 Google이 자체 개인정보처리방침을 가진 독립적인 컨트롤러로서 처리합니다.",
  age="Platinum Hunter는 16세 미만을 대상으로 하지 않습니다.",
  p39="커뮤니티 기능(랭킹, 클라우드 백업, 팁, 리뷰)은 당사 서버에 데이터를 저장하며, 동의하면 광고가 맞춤형으로 표시될 수 있습니다. 16세 미만인 사람이 앱을 사용하는 것을 알게 되면 서버에서 그 데이터를 삭제합니다.",
  crash="법적 근거: 오류를 수정하려는 당사의 정당한 이익입니다. 당사에 연락하여 이의를 제기할 수 있습니다.",
  tag8="(Google Play 밖에서 설치한 버전에만 해당)", tag9="(메시지함은 Google Play 밖에서만)",
  r9="요청하시면 이유를 알려 드리고 담당자가 다시 검토합니다.",
  r11="불법 콘텐츠를 발견하면 앱에서 신고하거나 링크 또는 게임 이름과 사유를 적어 당사에 연락해 주세요. 스페인어와 영어로 답변합니다. 자동 단어 필터가 게시할 때 텍스트를 숨길 수 있으며, 요청하시면 담당자가 검토합니다."),
'zh-Hans': dict(date="最后更新：2026年12月8日",
  p36="我们使用 Google（Firebase、Cloud Functions、Cloud Messaging 和 Crashlytics）作为处理者。在广告（AdMob）和购买（Google Play）方面，Google 作为独立的控制者行事，并适用其自身的隐私政策。",
  age="Platinum Hunter 不面向 16 岁以下的用户。",
  p39="社区功能（排行榜、云端备份、技巧和评论）会在我们的服务器上保存数据；如果你同意，广告可能会个性化。如果我们得知有未满 16 岁的人使用本应用，我们会从服务器删除其数据。",
  crash="法律依据：我们修复错误的正当利益；你可以写信给我们提出反对。",
  tag8="（仅限在 Google Play 以外安装的版本）", tag9="（消息收件箱仅限 Google Play 以外的版本）",
  r9="如果你提出要求，我们会告诉你原因，并由人工复核。",
  r11="如果你看到违法内容，请在应用中举报，或写信告诉我们链接或游戏名称以及原因。我们以西班牙语和英语答复。自动词语过滤器可能会在发布时隐藏文字；如果你提出要求，会由人工复核。"),
'zh-Hant': dict(date="最後更新：2026年12月8日",
  p36="我們使用 Google（Firebase、Cloud Functions、Cloud Messaging 和 Crashlytics）作為處理者。在廣告（AdMob）和購買（Google Play）方面，Google 作為獨立的控制者，並適用其自己的隱私權政策。",
  age="Platinum Hunter 不以未滿 16 歲的使用者為對象。",
  p39="社群功能（排行榜、雲端備份、技巧和評論）會在我們的伺服器上保存資料；如果你同意，廣告可能會個人化。如果我們得知有未滿 16 歲的人使用本應用程式，我們會從伺服器刪除其資料。",
  crash="法律依據：我們修正錯誤的正當利益；你可以寫信給我們提出反對。",
  tag8="（僅限在 Google Play 以外安裝的版本）", tag9="（訊息收件匣僅限 Google Play 以外的版本）",
  r9="如果你提出要求，我們會告訴你原因，並由人工重新審查。",
  r11="如果你看到違法內容，請在應用程式中檢舉，或寫信告訴我們連結或遊戲名稱以及原因。我們以西班牙文和英文回覆。自動字詞過濾器可能會在發布時隱藏文字；如果你提出要求，會由人工審查。"),
'ar': dict(date="آخر تحديث: 8 ديسمبر 2026",
  p36="نستخدم Google (Firebase وCloud Functions وCloud Messaging وCrashlytics) بصفتها معالِجًا للبيانات. وفي الإعلانات (AdMob) والمشتريات (Google Play) تعمل Google بصفتها مسؤولًا مستقلًا عن البيانات وفق سياسة الخصوصية الخاصة بها.",
  age="Platinum Hunter غير موجّه لمن هم دون 16 عامًا.",
  p39="تحفظ ميزات المجتمع (التصنيف والنسخة الاحتياطية السحابية والنصائح والمراجعات) بيانات على خادمنا، وقد تكون الإعلانات مخصصة إذا وافقت عليها. إذا علمنا أن شخصًا دون 16 عامًا يستخدم التطبيق، نحذف بياناته من الخادم.",
  crash="الأساس القانوني: مصلحتنا المشروعة في إصلاح الأخطاء؛ ويمكنك الاعتراض بمراسلتنا.",
  tag8="(فقط في الإصدارات المثبتة من خارج Google Play)", tag9="(صندوق الرسائل فقط خارج Google Play)",
  r9="إذا طلبت ذلك، سنخبرك بالسبب وسيراجع شخص القرار.",
  r11="إذا رأيت محتوى غير قانوني، أبلغ عنه في التطبيق أو راسلنا مع الرابط أو اسم اللعبة والسبب. نرد بالإسبانية والإنجليزية. قد يُخفي مرشح كلمات تلقائي نصًا عند نشره؛ وإذا طلبت ذلك يراجعه شخص."),
'hi': dict(date="अंतिम अपडेट: 8 दिसंबर 2026",
  p36="हम Google (Firebase, Cloud Functions, Cloud Messaging और Crashlytics) का उपयोग डेटा प्रोसेसर के रूप में करते हैं। विज्ञापन (AdMob) और खरीदारी (Google Play) में Google अपनी निजता नीति के साथ एक स्वतंत्र डेटा नियंत्रक के रूप में काम करता है।",
  age="Platinum Hunter 16 साल से कम उम्र के लोगों के लिए नहीं है।",
  p39="कम्युनिटी सुविधाएँ (रैंकिंग, क्लाउड बैकअप, टिप्स और रिव्यू) हमारे सर्वर पर डेटा रखती हैं, और अगर आप स्वीकार करते हैं तो विज्ञापन पर्सनलाइज़्ड हो सकते हैं। अगर हमें पता चलता है कि 16 साल से कम उम्र का कोई व्यक्ति ऐप इस्तेमाल कर रहा है, तो हम उसका डेटा सर्वर से हटा देते हैं।",
  crash="कानूनी आधार: गड़बड़ियाँ ठीक करने में हमारा वैध हित; आप हमें लिखकर आपत्ति कर सकते हैं।",
  tag8="(सिर्फ़ Google Play के बाहर से इंस्टॉल किए गए संस्करणों में)", tag9="(संदेशों का इनबॉक्स सिर्फ़ Google Play के बाहर)",
  r9="अगर आप पूछें, तो हम वजह बताएँगे और एक व्यक्ति इसकी दोबारा समीक्षा करेगा।",
  r11="अगर आपको गैरकानूनी सामग्री दिखे, तो ऐप में उसकी रिपोर्ट करें या लिंक या गेम का नाम और वजह के साथ हमें लिखें। हम स्पेनिश और अंग्रेज़ी में जवाब देते हैं। एक ऑटोमैटिक शब्द फ़िल्टर पोस्ट करते समय किसी टेक्स्ट को छिपा सकता है; अगर आप कहें, तो एक व्यक्ति उसकी समीक्षा करता है।"),
'id': dict(date="Terakhir diperbarui: 8 Desember 2026",
  p36="Kami menggunakan Google (Firebase, Cloud Functions, Cloud Messaging, dan Crashlytics) sebagai prosesor data. Untuk iklan (AdMob) dan pembelian (Google Play), Google bertindak sebagai pengendali data independen dengan kebijakan privasinya sendiri.",
  age="Platinum Hunter tidak ditujukan untuk orang di bawah 16 tahun.",
  p39="Fitur komunitas (peringkat, cadangan cloud, tips, dan ulasan) menyimpan data di server kami, dan iklan bisa dipersonalisasi jika kamu menyetujuinya. Jika kami tahu ada orang di bawah 16 tahun yang memakai aplikasi ini, kami menghapus datanya dari server.",
  crash="Dasar hukum: kepentingan sah kami untuk memperbaiki error; kamu bisa menolaknya dengan menulis kepada kami.",
  tag8="(hanya di versi yang dipasang dari luar Google Play)", tag9="(kotak pesan hanya di luar Google Play)",
  r9="Jika kamu meminta, kami akan memberi tahu alasannya dan seseorang akan meninjaunya.",
  r11="Jika kamu melihat konten ilegal, laporkan di aplikasi atau tulis kepada kami dengan tautan atau nama game dan alasannya. Kami menjawab dalam bahasa Spanyol dan Inggris. Filter kata otomatis bisa menyembunyikan teks saat dipublikasikan; jika kamu meminta, seseorang akan meninjaunya."),
'th': dict(date="อัปเดตล่าสุด: 8 ธันวาคม 2569",
  p36="เราใช้ Google (Firebase, Cloud Functions, Cloud Messaging และ Crashlytics) เป็นผู้ประมวลผลข้อมูลส่วนบุคคล ส่วนโฆษณา (AdMob) และการซื้อ (Google Play) Google ทำหน้าที่เป็นผู้ควบคุมข้อมูลส่วนบุคคลอิสระตามนโยบายความเป็นส่วนตัวของตนเอง",
  age="Platinum Hunter ไม่ได้มุ่งเป้าไปที่ผู้ที่อายุต่ำกว่า 16 ปี",
  p39="ฟีเจอร์ชุมชน (อันดับ ข้อมูลสำรองบนคลาวด์ เคล็ดลับ และรีวิว) จะเก็บข้อมูลไว้บนเซิร์ฟเวอร์ของเรา และโฆษณาอาจปรับตามความสนใจหากคุณยอมรับ หากเราทราบว่ามีผู้ที่อายุต่ำกว่า 16 ปีใช้แอป เราจะลบข้อมูลของผู้นั้นออกจากเซิร์ฟเวอร์",
  crash="ฐานทางกฎหมาย: ประโยชน์โดยชอบด้วยกฎหมายของเราในการแก้ไขข้อผิดพลาด คุณคัดค้านได้โดยเขียนถึงเรา",
  tag8="(เฉพาะเวอร์ชันที่ติดตั้งจากนอก Google Play)", tag9="(กล่องข้อความเฉพาะนอก Google Play)",
  r9="หากคุณขอ เราจะแจ้งเหตุผลและให้เจ้าหน้าที่ตรวจสอบอีกครั้ง",
  r11="หากคุณพบเนื้อหาที่ผิดกฎหมาย โปรดรายงานในแอปหรือเขียนถึงเราพร้อมลิงก์หรือชื่อเกมและเหตุผล เราตอบเป็นภาษาสเปนและภาษาอังกฤษ ตัวกรองคำอัตโนมัติอาจซ่อนข้อความขณะเผยแพร่ หากคุณขอ เจ้าหน้าที่จะตรวจสอบ"),
'vi': dict(date="Cập nhật lần cuối: 8 tháng 12 năm 2026",
  p36="Chúng tôi sử dụng Google (Firebase, Cloud Functions, Cloud Messaging và Crashlytics) làm bên xử lý dữ liệu. Với quảng cáo (AdMob) và giao dịch mua (Google Play), Google hoạt động như một bên kiểm soát dữ liệu độc lập, theo chính sách quyền riêng tư của riêng mình.",
  age="Platinum Hunter không dành cho người dưới 16 tuổi.",
  p39="Các tính năng cộng đồng (bảng xếp hạng, bản sao lưu đám mây, mẹo và bài nhận xét) lưu dữ liệu trên máy chủ của chúng tôi, và quảng cáo có thể được cá nhân hóa nếu bạn đồng ý. Nếu chúng tôi biết có người dưới 16 tuổi dùng ứng dụng, chúng tôi sẽ xóa dữ liệu của họ khỏi máy chủ.",
  crash="Cơ sở pháp lý: lợi ích chính đáng của chúng tôi trong việc sửa lỗi; bạn có thể phản đối bằng cách viết cho chúng tôi.",
  tag8="(chỉ trong các phiên bản cài đặt ngoài Google Play)", tag9="(hộp thư tin nhắn chỉ ngoài Google Play)",
  r9="Nếu bạn yêu cầu, chúng tôi sẽ cho biết lý do và một người sẽ xem xét lại.",
  r11="Nếu bạn thấy nội dung bất hợp pháp, hãy báo cáo trong ứng dụng hoặc viết cho chúng tôi kèm liên kết hoặc tên game và lý do. Chúng tôi trả lời bằng tiếng Tây Ban Nha và tiếng Anh. Bộ lọc từ tự động có thể ẩn một đoạn văn bản khi đăng; nếu bạn yêu cầu, một người sẽ xem xét."),
}

TERMS = ['. ', '。', '। ']


def first_end(loc, text):
    if loc == 'th':
        return text.index(' ข้อมูลบนเซิร์ฟเวอร์')
    return min(text.index(t) + len(t) for t in TERMS if t in text)


def last_start(loc, text):
    if loc == 'th':
        return text.rindex(' เราจะแจ้ง') + 1
    body = text.rstrip()
    cut = max(body.rfind(t, 0, len(body) - 1) + len(t) for t in TERMS if body.rfind(t, 0, len(body) - 1) >= 0)
    return cut


def sub_blocks(html, pat, changes):
    ms = list(pat.finditer(html))
    out, last = [], 0
    for i, m in enumerate(ms):
        if i in changes:
            out.append(html[last:m.start(2)]); out.append(changes[i](m.group(2))); last = m.end(2)
    out.append(html[last:])
    return ''.join(out), len(ms)


assert len(T) == 22, len(T)
for loc, t in T.items():
    f = os.path.join(TX, loc + '.json')
    d = json.load(open(f, encoding='utf-8'))
    if d.get('privacy_updated') == t['date']:
        print('ya aplicado', loc); continue  # no se lanza dos veces (duplicaría textos)
    sep = '' if loc in NOSPACE else ' '

    def p36(x, loc=loc, t=t, sep=sep):
        e = first_end(loc, x)
        return t['p36'] + sep + x[e:].lstrip()

    def p8(x, t=t):
        assert '</strong>' in x
        return x.replace('</strong>', '</strong> <em>' + t['tag8'] + '</em>', 1)

    html, n = sub_blocks(d['privacy_html'], PAT, {
        8: p8,
        9: lambda x, t=t, sep=sep: x.rstrip() + ' <em>' + t['tag9'] + '</em>',
        24: lambda x, t=t, sep=sep: x.rstrip() + sep + t['crash'],
        36: p36,
        38: lambda x, t=t: t['age'],
        39: lambda x, t=t: t['p39'],
    })
    assert n == 44, (loc, n)
    d['privacy_html'] = html

    def r9(x, loc=loc, t=t, sep=sep):
        s = last_start(loc, x)
        return x[:s].rstrip() + sep + t['r9']

    rhtml, rn = sub_blocks(d['rules_html'], RPAT, {
        9: r9,
        11: lambda x, t=t, sep=sep: x.rstrip() + sep + t['r11'],
    })
    assert rn == 14, (loc, rn)
    d['rules_html'] = rhtml
    d['privacy_updated'] = t['date']
    with open(f, 'w', encoding='utf-8') as fh:
        json.dump(d, fh, ensure_ascii=False, indent=2)
        fh.write('\n')
    print('ok', loc)
