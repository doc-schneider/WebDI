from DataStructures.Data import DataTable
from DataStructures.TableTypes import TableType, table_definitions
from Views.View_Factory import ViewFactory


class BiographyViewer():
    def __init__(self, viewer, jointable, mode="Timeline"):
        self.viewer = viewer
        self.table_show = viewer.datatable_show.table
        self.jointable = jointable
        self.update()

    def update(self):
        for ID_BIOGRAPHY_SECTION in self.table_show["ID_BIOGRAPHY_SECTION"].dropna():
            for key in self.jointable.keys():
                if (self.jointable[key].table["ID_BIOGRAPHY_SECTION"] == ID_BIOGRAPHY_SECTION).any():
                    ID = table_definitions[key]["PrimaryKey"]
                    IDs = self.jointable[key].table.loc[
                        self.jointable[key].table["ID_BIOGRAPHY_SECTION"] == ID_BIOGRAPHY_SECTION,
                        ID
                    ].values


    def view(self):

        return 123
