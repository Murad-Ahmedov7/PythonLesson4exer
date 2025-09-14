
from pathlib import Path
import os,json
import pygame
import time

folder = Path(r"C:\Users\User\PythonLesson4exer\musics")

files=list(folder.iterdir())



class Music:

    def __init__(self,username):
        self.username=username
        self.selected_music = ""
        self.is_list_selected = False
        self.is_mp3 = False
        self.is_wav = False


    def select_music_from_list(self):
        while True:

            with open("data.json", "r", encoding="utf-8") as f:
                json_data = json.load(f)


            if  not self.is_list_selected:
                raise  Exception ("Ilk once mahni listini secin")
            choice = int(input("Seçiminizi edin: "))

            if choice == 0:
                os.system("cls")
                self.choice_music_list()
                continue

            found=False


            all = list(json_data[self.username].items())

            if not (1 <= choice <= len(all)):
                print("Seçiminiz yanlışdır")
                continue

            file_name, time = all[choice - 1]
            # print(self.selected_music)

            if self.is_mp3 and file_name.endswith(".mp3"):
                print(choice, file_name)
                self.selected_music = file_name
                found = True
                self.is_mp3 = False

            elif self.is_wav and file_name.endswith(".wav"):
                print(choice, file_name)
                self.selected_music = file_name
                found = True
                self.is_wav = False

            if found:
                print("uğurla seçildi")
                self.play_selected_music()

            else:
                print("Seçiminiz yanlışdır ha")
                continue
            # self.play_selected_music()
            break


    def choice_music_list(self):
        while True:
            with open("data.json","r",encoding="utf-8") as f:
                json_data=json.load(f)
                if self.username not in json_data:
                    json_data.update({f"{self.username}": {f"{file.name}": "00:00" for file in files} })
                    with open("data.json", "w", encoding="utf-8") as f:
                        json.dump(json_data, f, ensure_ascii=False, indent=4)
                elif self.username in json_data:
                    with open("data.json", "r", encoding="utf-8") as f:
                        json_data=json.load(f)
            os.system("cls")
            self.is_list_selected = True
            print(f"username:{self.username}")
            print("1.mp3 mahniları\n2.wav mahnıları \n3.Bütun mahnılar")
            choice = int(input("Seçiminizi edin : "))

            if choice == 1:
                os.system('cls')
                print("0.Geri")

                all=list(json_data[self.username].items())

                for i in range (len(all)):
                    # print(i+1,all[i])
                    file_name,time = all[i]
                    if file_name.endswith(".mp3"):
                       print(i+1,file_name,time)
                       self.is_mp3=True
                       self.is_wav=False

                break


            elif choice == 2:
                all = list(json_data[self.username].items())
                os.system('cls')
                print("0.Geri")
                for i in range(len(all)):
                     file_name, time = all[i]
                     if file_name.endswith(".wav"):
                         print(i + 1, file_name, time)
                         self.is_wav = True
                         self.is_mp3=False
                break

            elif choice == 3:
                all = list(json_data[self.username].items())
                os.system('cls')
                print("0.Geri")
                for i in range(len(all)):
                    #print(i + 1, files[i].name)
                    file_name, time = all[i]
                    print(i + 1, file_name,time)
                break


            else:
                import time

                print("Seçiminiz yanlışdır, yenidən seçim edin")
                time.sleep(2)
                continue


    def play_selected_music(self):
        pygame.mixer.init()
        pygame.mixer.music.load(fr"{folder}\{self.selected_music}")

        pygame.mixer.music.play()

        input("Dayandırmaq üçün Enter basın...\n")



        pos = pygame.mixer.music.get_pos() // 1000  # millisaniyəni saniyəyə çevirir

        minutes,seconds = divmod(pos, 60)


        with open("data.json", "r", encoding="utf-8") as f:
            json_data = json.load(f)


        played_time=f"{minutes:02d}:{seconds:02d}"
        print(f"Played:{played_time}")

        json_data[self.username][self.selected_music]=played_time
        sorted_data = sorted(
            json_data[self.username].items(),
            key=lambda x: x[1],
            reverse=True
        )
        sorted_dict = dict(sorted_data)

        json_data[self.username]=sorted_dict
        pygame.mixer.music.stop()

        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(json_data, f, ensure_ascii=False, indent=4)


user=Music("Murad")
user.choice_music_list()
user.select_music_from_list()


