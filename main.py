import csv
import datetime
import os
import shutil
from skimage.io import imread
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

import numpy as np
# import matplotlib.pylab as plt
from tkinter.ttk import Treeview
import time
import cv2
from sklearn import metrics
import tkinter as tk
from tkinter import messagebox
from tkinter import Tk, messagebox, ttk
from tkinter import *
from scipy.fftpack import dct, idct
from tkinter.filedialog import askopenfilename
from tkinter.messagebox import askyesno
from PIL import Image, ImageTk
import numpy as np
from matplotlib import pyplot as plt
from matplotlib import pyplot as plt1
from matplotlib import pyplot as plt2
import tkinter.simpledialog

# import class_svm
import sample_data
from cnn import cnn
feature=0

class ar_vein():
    image=''
    path=''
    gray=''
    fname=''
    feature_value=0
    username=''
    def __init__(self):
        self.master = 'ar_master'
        self.title = 'Ayurvedic plant detection'
        self.titlec = 'Ayurvedic plant detection'
        self.backround_color = '#2F4F4F	'
        self.text_color = '#000'
        self.backround_image = 'images/background_hd.jpg'
        self.account_no=''
    def get_title(self):
        return self.title
    def get_titlec(self):
        return self.titlec
    def get_backround_color(self):
        return self.backround_color
    def get_text_color(self):
        return self.text_color
    def get_backround_image(self):
        return self.backround_image
    def get_account_no(self):
        return self.account_no
    def set_account_no(self,acc):
        self.account_no=acc
    def home_window(self):
        home_window_root=Tk()
        w = 950
        h = 600
        ws = home_window_root.winfo_screenwidth()
        hs = home_window_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        home_window_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        home_window_root.title(self.title)
        home_window_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file=self.backround_image)
        canvas = Canvas(home_window_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        canvas.create_text(470, 40, text=self.titlec, font=("Times New Roman", 24), fill=self.text_color)
        def clickHandler(event):
            tt = ar_vein
            tt.user_registration(event)
        image = Image.open('images/admin.png')
        img = image.resize((150, 150))
        my_img = ImageTk.PhotoImage(img)
        image_id = canvas.create_image(450, 270, image=my_img)
        canvas.tag_bind(image_id, "<1>", clickHandler)
        ###


        ###
        admin_id = canvas.create_text(460, 420, text="START", font=("Times New Roman", 24), fill=self.text_color)
        canvas.tag_bind(admin_id, "<1>", clickHandler)
        ###

        home_window_root.mainloop()
    def user_registration(self):
        user_registration_root = Toplevel()
        user_registration_root.attributes('-topmost', 'true')
        get_data = ar_vein()
        w = 950
        h = 600
        ws = user_registration_root.winfo_screenwidth()
        hs = user_registration_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        user_registration_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        user_registration_root.title(get_data.get_title())
        user_registration_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        canvas = Canvas(user_registration_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        admin_id2 = canvas.create_text(500, 70, text="SELECT IMAGE", font=("Times New Roman", 24), fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(200, 200, text="PATH", font=("Times New Roman", 24), fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(200, 325, text="FILE", font=("Times New Roman", 24), fill=get_data.get_text_color())
        e1 = Entry(user_registration_root, font=('times', 15, ' bold '),width=40)
        canvas.create_window(480, 200, window=e1)
        e2 = Entry(user_registration_root, font=('times', 15, ' bold '),width=40)
        canvas.create_window(480, 325, window=e2)
        def select_image():
            dir = r'data'
            if not os.path.exists(dir):
                os.mkdir(dir)
            # for f in os.listdir(dir):
            #     os.remove(os.path.join(dir, f))
            if not os.path.exists(dir):
                os.makedirs(dir)
            csv_file_path = askopenfilename( parent=user_registration_root)
            fpath = os.path.dirname(os.path.abspath(csv_file_path))
            fname = (os.path.basename(csv_file_path))
            fsize = os.path.getsize(csv_file_path)
            e1.delete(0, END)
            e1.insert(0, fpath)
            e2.insert(0, fname)
            get_data.path=os.path.abspath(csv_file_path)
            destination=os.path.join("data","input.png")
            # print(destination)
            shutil.copy(os.path.abspath(csv_file_path), destination)
        def next_image():
            user_registration_root.destroy()
            tt = ar_vein()
            tt.image_grayscale()
        b1 = Button(user_registration_root,text='Select Image',command=select_image ,font=('times', 15, ' bold '), width=20)
        canvas.create_window(300, 425, window=b1)
        b2 = Button(user_registration_root, text='Next',command=next_image ,font=('times', 15, ' bold '), width=20)
        canvas.create_window(580, 425, window=b2)
        user_registration_root.mainloop()
    def image_grayscale(self):
        image_grayscale_root = Toplevel()
        image_grayscale_root.attributes('-topmost', 'true')
        get_data = ar_vein()
        w = 950
        h = 600
        ws = image_grayscale_root.winfo_screenwidth()
        hs = image_grayscale_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        image_grayscale_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        image_grayscale_root.title(get_data.get_title())
        image_grayscale_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        canvas = Canvas(image_grayscale_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        admin_id2 = canvas.create_text(500, 70, text="IMAGE GRAYSCALE", font=("Times New Roman", 24),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(250, 195, text="RGB IMAGE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(580, 195, text="GRAYSCALE IMGE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        filapath = 'data/input.png'
        img = Image.open(filapath).convert('L')
        img.save('data/greyscale.png')
        def select_image():
            canvas.itemconfig(image_id2, state='normal')
            canvas.update()
            time.sleep(1)
        def next_image():
            image_grayscale_root.destroy()
            tt = ar_vein()
            tt.median_filter()
        image1 = Image.open('data/input.png')
        img1 = image1.resize((250, 250))
        my_img = ImageTk.PhotoImage(img1)
        image_id1 = canvas.create_image(300, 350, image=my_img)
        image1 = Image.open('data/greyscale.png')
        img1 = image1.resize((250, 250))
        my_img1 = ImageTk.PhotoImage(img1)
        global image_id2
        image_id2 = canvas.create_image(600, 350,  image=my_img1, state='hidden')
        b1 = Button(image_grayscale_root, text='Grayscale', command=lambda:select_image(), font=('times', 15, ' bold '),width=20)
        b1.pack()
        canvas.create_window(300, 525, window=b1)
        b2 = Button(image_grayscale_root, text='Next', command=next_image, font=('times', 15, ' bold '), width=20)
        canvas.create_window(600, 525, window=b2)
        image_grayscale_root.mainloop()
    def median_filter(self):
        median_filter_root = Toplevel()
        median_filter_root.attributes('-topmost', 'true')
        get_data = ar_vein()
        w = 950
        h = 600
        ws = median_filter_root.winfo_screenwidth()
        hs = median_filter_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        median_filter_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        median_filter_root.title(get_data.get_title())
        median_filter_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        canvas = Canvas(median_filter_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        admin_id2 = canvas.create_text(500, 70, text="NOISE REMOVE", font=("Times New Roman", 24),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(250, 195, text="GRAYSCALE IMAGE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(550, 195, text="DCT FILTER", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        def select_image():
            canvas.itemconfig(image_id2, state='normal')
            canvas.update()
            time.sleep(1)
        def next_image():
            median_filter_root.destroy()
            tt = ar_vein()
            tt.boundary_detection()
        image1 = Image.open('data/greyscale.png')
        img1 = image1.resize((250, 250))
        my_img = ImageTk.PhotoImage(img1)
        image_id1 = canvas.create_image(300, 350, image=my_img)
        def dct2(a):
            return dct(dct(a.T, norm='ortho').T, norm='ortho')
        def dct1(a):
            return idct(idct(a.T, norm='ortho').T, norm='ortho')
        im = (imread(r'data/input.png'))
        imF = dct2(im)
        im1 = dct1(imF)
        dd = np.allclose(im, im1)
        np.allclose(im, im1)
        path=('data/dct.png')
        cv2.imwrite(path, im1)
        image1 = Image.open('data/dct.png')
        img1 = image1.resize((250, 250))
        my_img1 = ImageTk.PhotoImage(img1)
        global image_id2
        image_id2 = canvas.create_image(600, 350, image=my_img1, state='hidden')
        b1 = Button(median_filter_root, text='DCT Filter', command=lambda: select_image(),
                    font=('times', 15, ' bold '), width=20)
        b1.pack()
        canvas.create_window(300, 525, window=b1)
        b2 = Button(median_filter_root, text='Next', command=next_image, font=('times', 15, ' bold '), width=20)
        canvas.create_window(600, 525, window=b2)
        median_filter_root.mainloop()


    def boundary_detection(self):
        boundary_detection_root = Toplevel()
        boundary_detection_root.attributes('-topmost', 'true')
        get_data = ar_vein()
        w = 950
        h = 600
        ws = boundary_detection_root.winfo_screenwidth()
        hs = boundary_detection_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        boundary_detection_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        boundary_detection_root.title(get_data.get_title())
        boundary_detection_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        canvas = Canvas(boundary_detection_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        admin_id2 = canvas.create_text(500, 70, text="SEGMENATION", font=("Times New Roman", 24),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(250, 195, text="DCT FILTER", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(550, 195, text="SEGMENATION IMAGE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())

        def select_image():
            canvas.itemconfig(image_id2, state='normal')
            canvas.update()
            time.sleep(1)

        def next_image():
            boundary_detection_root.destroy()
            tt = ar_vein()
            tt.feature_extraction()

        from PIL import Image, ImageEnhance
        image1 = Image.open('data/dct.png')
        img1 = image1.resize((250, 250))
        my_img = ImageTk.PhotoImage(img1)
        image_id1 = canvas.create_image(300, 350, image=my_img)


        from PIL import  ImageFilter
        im = Image.open(r"data/dct.png")
        # image = image.convert("L")
        # image = image.filter(ImageFilter.FIND_EDGES)
        # image.save(r"data/morphological.png")
        im3 = ImageEnhance.Color(im)

        # showing resultant image
        # im3.enhance(0.0).show()

        #############################################################################
        from PIL import ImageFilter
        image = im3.enhance(0.0)
        # image = image.convert("L")
        # image = image.filter(ImageFilter.FIND_EDGES)
        image.save(r"data/morphological.png")

        image1 = Image.open('data/morphological.png')
        img1 = image1.resize((250, 250))
        my_img1 = ImageTk.PhotoImage(img1)
        global image_id2
        image_id2 = canvas.create_image(600, 350, image=my_img1, state='hidden')
        b1 = Button(boundary_detection_root, text='Segmentation', command=lambda: select_image(),
                    font=('times', 15, ' bold '), width=20)
        b1.pack()
        canvas.create_window(300, 525, window=b1)
        b2 = Button(boundary_detection_root, text='Next', command=next_image, font=('times', 15, ' bold '), width=20)
        canvas.create_window(600, 525, window=b2)
        boundary_detection_root.mainloop()
    def feature_extraction(self):
        feature_extraction_root = Toplevel()
        feature_extraction_root.attributes('-topmost', 'true')
        get_data = ar_vein()
        w = 950
        h = 600
        ws = feature_extraction_root.winfo_screenwidth()
        hs = feature_extraction_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        feature_extraction_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        feature_extraction_root.title(get_data.get_title())
        feature_extraction_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        canvas = Canvas(feature_extraction_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        admin_id2 = canvas.create_text(500, 70, text="FEATURE EXTRACTION", font=("Times New Roman", 24),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(250, 195, text="SEGMENATION IMAGE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(550, 195, text="FEATURE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())

        def select_image():
            canvas.itemconfig(image_id2, state='normal')
            canvas.update()
            time.sleep(1)

        def next_image():
            feature_extraction_root.destroy()
            tt = ar_vein()
            tt.classification()
        from PIL import Image, ImageEnhance
        image1 = Image.open('data/morphological.png')
        img1 = image1.resize((250, 250))
        my_img = ImageTk.PhotoImage(img1)
        image_id1 = canvas.create_image(300, 350, image=my_img)

        import cv2

        # Import the image
        file_name = "data/dct.png"

        # Read the image
        src = cv2.imread(file_name, 1)

        # Convert image to image gray
        tmp = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)

        # Applying thresholding technique
        _, alpha = cv2.threshold(tmp, 0, 255, cv2.THRESH_BINARY)

        # Using cv2.split() to split channels
        # of coloured image
        b, g, r = cv2.split(src)

        # Making list of Red, Green, Blue
        # Channels and alpha
        rgba = [b, g, r, alpha]

        # Using cv2.merge() to merge rgba
        # into a coloured/multi-channeled image
        dst = cv2.merge(rgba, 4)

        # Writing and saving to a new image
        cv2.imwrite("gfg_white.png", dst)

        import cv2

        img_rgb = cv2.imread('gfg_white.png')

        Conv_hsv_Gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)

        ret, mask = cv2.threshold(Conv_hsv_Gray, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)

        img_rgb[mask == 255] = [255, 0, 0]
        cv2.imwrite("mask.png", img_rgb)



        # cv2.imshow("imgOriginal", img_rgb)  # show windows
        #
        # cv2.imshow("mask", mask)  # show windows
        #
        # cv2.waitKey(0)

        img = cv2.imread('mask.png', 0)
        from numpy import asarray
        numpydata = asarray(img)
        z = []
        for x in numpydata:
            for y in x:
                z.append(int(y))
        nn = cnn([2, 2, 1])
        nn.feature_extract(z)
        feature = nn.result()
        # print(feature)
        ar_vein.feature_value=feature
        image1 = Image.open('mask.png')
        img1 = image1.resize((250, 250))
        my_img1 = ImageTk.PhotoImage(img1)
        global image_id2
        image_id2 = canvas.create_image(600, 350, image=my_img1, state='hidden')
        b1 = Button(feature_extraction_root, text='Feature', command=lambda: select_image(),
                    font=('times', 15, ' bold '), width=20)
        b1.pack()
        canvas.create_window(300, 525, window=b1)
        b2 = Button(feature_extraction_root, text='Next', command=next_image, font=('times', 15, ' bold '), width=20)
        canvas.create_window(600, 525, window=b2)
        feature_extraction_root.mainloop()

    def classification(self):
        classification_root = Toplevel()
        # classification_root.attributes('-topmost', 'true')
        get_data = ar_vein()
        w = 950
        h = 600
        ws = classification_root.winfo_screenwidth()
        hs = classification_root.winfo_screenheight()
        x = (ws / 2) - (w / 2)
        y = (hs / 2) - (h / 2)
        classification_root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        self.bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        classification_root.title(get_data.get_title())
        classification_root.resizable(False, False)
        bg = ImageTk.PhotoImage(file='images/background_hd.jpg')
        canvas = Canvas(classification_root, width=200, height=300)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg, anchor=NW)
        admin_id2 = canvas.create_text(500, 70, text="CLASSIFICATION", font=("Times New Roman", 24),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(250, 195, text="IMAGE", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())
        admin_id2 = canvas.create_text(550, 195, text="FEATURE VALUE", font=("Times New Roman", 15),fill=get_data.get_text_color())

        admin_id2 = canvas.create_text(550, 195, text="", font=("Times New Roman", 15),
                                       fill=get_data.get_text_color())

        def write_dataset(feature, age):
            file = 'training-dataset.csv'
            pr_chk = 0
            with open(file) as f:
                reader = csv.DictReader(f, delimiter=',')
                for row in reader:
                    t1 = row['feature']
                    a, b = int(t1), int(feature)
                    if a == b:
                        pr_chk += 1
            if pr_chk == 0:
                file1 = 'training-dataset1.csv'
                with open(file) as f, open('training-dataset1.csv', 'w', encoding='utf-8',
                                           newline='')as csvfile:
                    reader = csv.DictReader(f, delimiter=',')
                    filewriter = csv.writer(csvfile, delimiter=',', quoting=csv.QUOTE_MINIMAL)
                    filewriter.writerow(
                        ['feature', 'data'])
                    for row in reader:
                        t1 = row['feature']
                        t2 = row['data']

                        filewriter.writerow([t1, t2])
                    filewriter.writerow([feature, age])
                shutil.copy('training-dataset1.csv', file)
                os.remove(file1)
                messagebox.showinfo(title="info", message="Success",parent=classification_root)
            else:
                messagebox.showinfo(title="info", message="Already Trained",parent=classification_root)
        def training():
            name = "train"
            if os.path.exists(name):
                h = 0
            else:
                os.mkdir(name)
            age = txt2.get()

            gender = txt3.get()
            gender = (gender.lower()).strip()
            if (age == ""):
                messagebox.showinfo(title="info", message="Enter Data",parent=classification_root)
            elif (gender == ""):
                messagebox.showinfo(title="info", message="Enter Data",parent=classification_root)
            else:
                name1 = "train\\" + gender
                if os.path.exists(name1):
                    j = 0;
                else:
                    os.mkdir(name1)
                write_dataset(feature=gender, age=age)
        def testing1():
            noi = 0
            actual = [1]
            predicted = [1]
            aci = 0
            a = sample_data.student.x


            file = "training-dataset.csv"
            data = ar_vein.feature_value
            with open(file) as f:
                reader = csv.DictReader(f, delimiter=',')
                age1 = 0
                vv = 0
                # print(a)
                actual.append(0)
                for row in reader:
                    id = row['feature']
                    ardata = row['data']
                    result = ""
                    noi += 1
                    result1 = int(id) - int(data)
                    actual.append(1)
                    if result1 == 0:
                        rrr = ardata
                        result = str(rrr)
                        aci += 1
                        predicted.append(1)
                        break
                    else:
                        predicted.append(0)
                        result1 = abs(result1)
                        if vv == 0:
                            rrr = ardata
                            vv = result1
                            aci += 1
                        elif int(result1) < int(vv):
                            vv = result1
                            rrr = ardata
                            aci += 1
                    result = str(rrr)
                b = datetime.datetime.now()
                ad = len(str(aci))
                predict = b - a
                fxv, fxy = str(predict), a
                bn = sample_data.student.acc - (aci / 100)
                fyv = fxv.split(':')
                sample_data.student.d1 += float(fyv[2]) * sample_data.student.a1
                sample_data.student.d2 += float(fyv[2]) * sample_data.student.a2






                # confusion_matrix = metrics.confusion_matrix(a1, b1)
                # cm_display = metrics.ConfusionMatrixDisplay(confusion_matrix=confusion_matrix,
                #                                             display_labels=[False, True])
                # cm_display.plot()
                # plt.savefig('ConfusionMatrix.png')
                # im = Image.open(r"ConfusionMatrix.png")
                # im1 = im.resize((400, 400), Image.Resampling.LANCZOS)
                # im1.show()

                # plt3.show()
                messagebox.showinfo(title="Result", message=str(result), parent=classification_root)
                import class_svm
                svm_obj = class_svm.svm_claffification()

                # disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=[0, 1])
                # import matplotlib.pyplot as plt
                # disp.plot(cmap=plt.cm.Blues)
                # plt.xticks(rotation=90)
                # plt.title("Confusion Matrix")


                svm_accuray = (svm_obj.find_result() * 100)
                names = ['Existing', 'Proposed']

                size = [len(actual), len(predicted)]
                size.sort()
                a1 = actual[:int(size[0])]
                b1 = predicted[:int(size[0])]
                values = [svm_accuray, bn]
                colors = ['orange', 'green']
                plt1.bar(names, values, color=colors)
                plt1.suptitle('Accuracy')
                plt1.xlabel('Category')
                plt1.ylabel('Value')
                plt1.show()


                values1 = [sample_data.student.d1, sample_data.student.d2]
                plt.plot(names, values1, marker='o')
                plt.suptitle('Duration')
                plt.xlabel('Category')
                plt.ylabel('time(ms)')
                plt.show()

                svm_obj.show_matrix()


        from PIL import Image, ImageEnhance
        image1 = Image.open('mask.png')
        img1 = image1.resize((250, 250))
        my_img = ImageTk.PhotoImage(img1)
        image_id1 = canvas.create_image(300, 350, image=my_img)

        txt2 = Entry(classification_root, width=20, font=('times', 15, ' bold '), text='')
        # txt2.place(x=600, y=300)
        canvas.create_window(600, 300, window=txt2)

        # lbl2 = Label(classification_root, justify=RIGHT, text="DATA", width=20,  height=2, font=('times', 15, ' bold '))
        # lbl2.place(x=330, y=195)
        txt3 = Entry(classification_root, width=20, font=('times', 15, ' bold '),text='')
        txt3.place(x=600, y=250)
        # txt3.pack()
        canvas.create_window(600, 250, window=txt3)
        txt3.config(text=str(''))
        # txt3.place(x=550, y=210)
        txt3.delete(0, END)
        txt3.insert(0, str(ar_vein.feature_value))

        b1 = Button(classification_root, text='Training', command=lambda: training(),font=('times', 15, ' bold '), width=20)
        b1.pack()
        canvas.create_window(600, 400, window=b1)
        b2 = Button(classification_root, text='Testing', command=testing1, font=('times', 15, ' bold '), width=20)
        canvas.create_window(600,450, window=b2)
        classification_root.mainloop()
ar=ar_vein()
root=ar.home_window()
# ar.user_home()