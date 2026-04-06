import googletrans as gt
import asyncio
import time

async def LangDetect(txt):
    inf = await gt.Translator().detect(txt)
    return inf.lang, inf.confidence

async def CodeLang(lang):
    lang = lang.lower()

    for code, name in gt.LANGUAGES.items():
        if lang == code or lang == name:
            return code, name
        
    return None, None

async def TransLate(string, lang):
    try:
        tr = await gt.Translator().translate(string, dest=lang)
        return tr.text
    except:
        return "Помилка перекладу"

async def main():
    try:
        with open("Steve_Jobs.txt", 'r', encoding='utf-8') as file:
            text = file.read()
            print("Ім'я файлу:", file.name)
    except:
        print("Помилка читання файлу")
        return

    print("Кількість символів у файлі:", len(text))

    TxtList = [s.strip() for s in text.split(".") if s.strip()]

    dest_code, dest_name = await CodeLang("de")
    
    print("\n--------------Асинхронний переклад--------------")
    start = time.perf_counter()

    tasks = []

    for sentence in TxtList:
        task_lang = asyncio.create_task(LangDetect(sentence))
        task_tr = asyncio.create_task(TransLate(sentence, dest_code))
        tasks.append((sentence, task_lang, task_tr))

    for i, (sentence, task_lang, task_tr) in enumerate(tasks, 1):
        lang, conf = await task_lang
        translation = await task_tr

        lang_name = gt.LANGUAGES.get(lang, "невідомо")

        print("\nРечення", i, ":", sentence)
        print("Мова оригіналу:", lang_name, "(", lang, ")", "Confidence:", conf)
        print("Переклад:", translation)
        print("Мова перекладу:", dest_name, "(", dest_code, ")")
    
    end = time.perf_counter()
    print("\nЧас роботи:", end - start, "секунд")
    
    print("\n--------------Синхронний переклад--------------")

    start = time.perf_counter()

    for i, sentence in enumerate(TxtList, 1):
        lang, conf = await LangDetect(sentence)
        lang_name = gt.LANGUAGES.get(lang, "невідомо")

        translation = await TransLate(sentence, dest_code)

        print("\nРечення", i, ":", sentence)
        print("Мова оригіналу:", lang_name, "(", lang, ")", "Confidence:", conf)
        print("Переклад:", translation)
        print("Мова перекладу:", dest_name, "(", dest_code, ")")

    end = time.perf_counter()
    print("\nЧас роботи:", end - start, "секунд")

asyncio.run(main())