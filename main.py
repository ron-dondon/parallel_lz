from task1 import Dowload    #импортируем классы 
from task2 import run_processes
from task3 import run_comparison

def main():
    url_list = [    #список сайтов для многопоточного скачивания
        'https://www.google.com',
        'https://www.cloudflare.com',
        'https://www.mozilla.org',
        'https://www.microsoft.com',
        'https://www.amazon.com',
        'https://www.wikipedia.org',
        'https://www.python.org',
        'https://www.w3.org',
        'https://www.stackoverflow.com',
        'https://www.github.com'
    ]
    thread_result = Dowload(url_list) #создаем объект
    thread_result.dowload_url() #обычное скачивание
    thread_result.dowload_threads() #скачивание в потоках
    run_processes() #генерация и обработка чисел в разных процессах
    zd = [1, 2, 3, 4, 5] #список задержек
    run_comparison(zd) #сравниваем асинхронную и синхронную блокировку

if __name__ == '__main__':
    main()