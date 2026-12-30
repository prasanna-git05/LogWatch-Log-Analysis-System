def generate_report(errors):

    with open("reports/error_report.txt", "w") as file:

        file.write("LOGWATCH ERROR REPORT\n")
        file.write("=====================\n\n")

        for error in errors:
            file.write(error + "\n")

    print("Error report generated successfully!")