import sys, os, io
import traceback
import pytesseract
import pandas as pd
import cv2

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


def count_table_rows_columns(img):
    # img = cv2.imread(img)
    if img is None:
        raise ValueError("Image not found")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh = cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,15,3)
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT,(img.shape[1]//2,1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT,(1,img.shape[0]//2))
    h = cv2.morphologyEx(thresh,cv2.MORPH_OPEN,h_kernel,iterations=2)
    v = cv2.morphologyEx(thresh,cv2.MORPH_OPEN,v_kernel,iterations=2)
    hc,_ = cv2.findContours(h,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    vc,_ = cv2.findContours(v,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    r = len(hc)-1 if len(hc)>1 else len(hc)
    c = len(vc)-1 if len(vc)>1 else len(vc)
    return r,c

def bold_table_lines(img):
    if img is None:
        raise ValueError("Invalid image input")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh = cv2.adaptiveThreshold(gray, 255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,15, 5)

    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
    vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 40))
    horizontal = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, horizontal_kernel, iterations=2)
    vertical = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, vertical_kernel, iterations=2)
    table_lines = cv2.add(horizontal, vertical)

    thick_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    bold_lines = cv2.dilate(table_lines, thick_kernel, iterations=2)
    result = img.copy()
    result[bold_lines > 0] = (0, 0, 0)
    return result

def split_tables_cells(img):
    try:
        total_rows,total_columns = count_table_rows_columns(img)
        print(f"Found {total_rows} rows and {total_columns} columns. So, table is {total_rows} X {total_columns}")
        # img = cv2.imread(img)
        if img is None:
            raise ValueError("Image not found")
        gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        thresh = cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,15,3)
        hk = cv2.getStructuringElement(cv2.MORPH_RECT,(60,1))
        vk = cv2.getStructuringElement(cv2.MORPH_RECT,(1,60))
        h = cv2.morphologyEx(thresh,cv2.MORPH_OPEN,hk,iterations=2)
        v = cv2.morphologyEx(thresh,cv2.MORPH_OPEN,vk,iterations=2)
        mask = cv2.add(h,v)
        contours,_ = cv2.findContours(mask,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
        cells=[]
        for cnt in contours:
            x,y,w,hc = cv2.boundingRect(cnt)
            if w>40 and hc>40:
                cells.append((x,y,w,hc))
        cells = sorted(cells,key=lambda b:(b[1],b[0]))
        rows=[]
        thresh_y=25
        for cell in cells[1:]:
            x,y,w,hc = cell
            placed=False
            for r in rows:
                if abs(r[0][1]-y)<thresh_y:
                    r.append(cell)
                    placed=True
                    break
            if not placed:
                rows.append([cell])
        for r in rows:
            r.sort(key=lambda b:b[0])
        table=[]
        for r in rows:
            row=[]
            for x,y,w,hc in r:
                ci = img[y:y+hc,x:x+w]
                g = cv2.cvtColor(ci,cv2.COLOR_BGR2GRAY)
                t = pytesseract.image_to_string(g,lang="mar+eng",config="--psm 6").strip().replace("\n"," ")
                row.append(t)
            table.append(row)
        if not len(table):
            return {}
        header = table[0]
        data = table[1:]
        df = pd.DataFrame(data,columns=header)
        return_dict = dict()
        for k, v in df.to_dict().items():
            v = dict(v)
            return_dict[k] = list(v.values())
        return return_dict
    except Exception as e:
        print(e)
        return {}
