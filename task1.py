#вариант 1
import threading as td #библиотеки
import time 
import requests

class Dowload: #создаём класс 
    def __init__(self,urls):
        self.urls = urls #список адресов в объект
    def no_url(self,url):
        return requests.get(url)
    def dowload_url(self):
        start = time.time() #время начала работы
        for url in self.urls: #создаём цикл
            self.no_url(url) #скачиваем
        end = time.time() #время окончания
        result = end - start #считаем потраченное время
        print(f"Скачивание url без использования потока длилось {result} секунд")
    def dowload_threads(self):
        st_time = time.time()
        list = [] #создаём пустой список
        for url in self.urls: 
            thread = td.Thread(target = self.no_url,args = (url,)) #создаем отдельный поток
            list.append(thread) #добавляем поток в наш список
            thread.start() #запускаем его
        for thread in list: #цикл 
            thread.join() #основной поток замораживаеься и ждет, пока этот не выполнится
        end_time = time.time() #конец работы всех потоков
        res_time = end_time - st_time #считаем потраченное время
        print(f"Скачивание url с использованием потоков длилось {res_time} секунд")