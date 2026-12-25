
# ==========================================
# BLOCK 1: IMPORT LIBRARIES
# ==========================================


from tabulate import tabulate


from fpdf import FPDF


# ==========================================
# BLOCK 2: PREPARE REPORT DATA
# ==========================================

def prepare_rows(results_list):

    headers = ["Name", "Status", "Code", "Time (ms)"]

    rows = []

    for result_object in results_list:

        rows.append([
            result_object.target.name,
            result_object.status,

            result_object.code if result_object.code is not None else "N/A",

            result_object.elapsed_ms if result_object.elapsed_ms is not None else "N/A"
        ])

    return headers, rows


# ==========================================
# BLOCK 3: DISPLAY REPORT IN TERMINAL
# ==========================================

def display_terminal_report(headers, rows):

  
    terminal_table = tabulate(
        rows,
        headers=headers,
        tablefmt="grid"
    )

    print(terminal_table)


# ==========================================
# BLOCK 4: CREATE PDF REPORT
# ==========================================

# ------------------------------------------
# BLOCK 4.1: PDF DESIGN FUNCTION
# ------------------------------------------

def design_pdf(pdf, headers, rows):


   
    pdf.add_page(orientation="L")

 
    pdf.set_auto_page_break(auto=True, margin=15)



   
    pdf.set_font("Helvetica", style="B", size=20)

    pdf.set_text_color(25, 55, 100)

    
    pdf.cell(
        0, 15, "Network Health Report",
        align="C", new_x="LMARGIN", new_y="NEXT"
    )

    pdf.ln(5)



    column_widths = [65, 35, 35, 45]
    row_height = 12

    pdf.set_draw_color(180, 180, 180)



  
    pdf.set_font("Helvetica", style="B", size=12)

    pdf.set_fill_color(30, 60, 110)

    pdf.set_text_color(255, 255, 255)

    for i in range(len(headers)):

     
        pdf.cell(
            column_widths[i], row_height, str(headers[i]),
            border=1, align="C", fill=True
        )

    pdf.ln()



    pdf.set_font("Helvetica", size=11)

    for row in rows:


        pdf.set_fill_color(235, 242, 250)

        pdf.set_text_color(40, 40, 40)

       
        pdf.cell(
            column_widths[0], row_height, str(row[0]),
            border=1, align="C", fill=True
        )


       
        if row[1] == "UP":

            pdf.set_fill_color(210, 245, 220)
            pdf.set_text_color(0, 120, 40)

        elif row[1] == "DOWN":

            pdf.set_fill_color(255, 215, 215)
            pdf.set_text_color(180, 0, 0)

        elif row[1] == "SLOW":

            pdf.set_fill_color(255, 240, 190)
            pdf.set_text_color(160, 100, 0)

        else:

            pdf.set_fill_color(235, 235, 235)
            pdf.set_text_color(40, 40, 40)


    
        pdf.cell(
            column_widths[1], row_height, str(row[1]),
            border=1, align="C", fill=True
        )


   
        pdf.set_fill_color(235, 242, 250)
        pdf.set_text_color(40, 40, 40)

     
        pdf.cell(
            column_widths[2], row_height, str(row[2]),
            border=1, align="C", fill=True
        )


     
        pdf.cell(
            column_widths[3], row_height, str(row[3]),
            border=1, align="C", fill=True
        )

        pdf.ln()


# ------------------------------------------
# BLOCK 4.2: CREATE AND SAVE PDF
# ------------------------------------------

def create_pdf_report(headers, rows):

    pdf = FPDF()

    design_pdf(pdf, headers, rows)

    pdf.output("report.pdf")


# ==========================================
# BLOCK 5: MAIN REPORT FUNCTION
# ==========================================

def print_summary(results_list):

    headers, rows = prepare_rows(results_list)

    display_terminal_report(headers, rows)

    create_pdf_report(headers, rows)


# ==========================================
# BLOCK 6: HOW TO USE REPORT IN MAIN.PY
# ==========================================


# from report import print_summary


# ------------------------------------------
# EXAMPLE 2: DISPLAY REPORT AFTER CHECKING
# ------------------------------------------

# Assume that results contains a list of Result objects
# returned by check_target() in checks.py.

# Project Function: print_summary
# print_summary(results)





# ==========================================
# END OF REPORT.PY
# ==========================================
