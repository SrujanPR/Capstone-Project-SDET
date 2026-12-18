from openpyxl import load_workbook


class ExcelUtils:
    """Common helper code for reading test data from Excel."""

    @staticmethod
    def read_credentials(file_path, sheet_name=None):
        workbook = load_workbook(file_path, data_only=True)
        sheet = workbook[sheet_name] if sheet_name else workbook.active

        headers = [str(cell.value).strip() for cell in sheet[1]]
        values = [cell.value for cell in sheet[2]]
        data = dict(zip(headers, values))

        workbook.close()
        return str(data["User ID"]).strip(), str(data["Password"]).strip()