from dash import Input, Output, callback, ctx, dcc, ALL
from flask import session

from DataStructures.TableTypes import TableType, table_definitions
from pages.table import init_Table
from pages.timeline import init_Timeline
from pages.album import init_Album


# Click  box for redirect
# TODO n-clicks = 0 abfangen wie in button-home?
@callback(
    Output("url-redirect", "href"),
    [
        Input({"type": "button-home", "index": ALL}, "n_clicks"),
        Input({"type": "album_box", "index": ALL}, "n_clicks"),
        Input({"type": "box-timeline", "index": ALL}, "n_clicks"),
        Input({"type": "box-table", "index": ALL}, "n_clicks"),
    ],
    prevent_initial_call=True
)
def click_box(n_clicks_list_home, n_clicks_list_album, n_clicks_list_timeline, n_clicks_list_table):
    if any(c > 0 for c in n_clicks_list_home if c is not None):
        if ctx.triggered_id["index"] == TableType.ALBUM.name:
            session['timeline_content'] = TableType.ALBUM.name
            return "/timeline"
        elif ctx.triggered_id["index"] == TableType.FILM.name:
            session['table_content'] = TableType.FILM.name
            return "/table"
        elif ctx.triggered_id["index"] == TableType.MESSAGE.name:
            session['timeline_content'] = TableType.MESSAGE.name
            return "/timeline"
        elif ctx.triggered_id["index"] == TableType.NOTE.name:
            session['timeline_content'] = TableType.NOTE.name
            return "/timeline"
        elif ctx.triggered_id["index"] == TableType.DOCUMENT_COLLECTION.name:
            session['table_content'] = TableType.DOCUMENT_COLLECTION.name
            return "/table"
    elif any(c is not None for c in n_clicks_list_album):
        ix = ctx.triggered_id["index"]
        AlbumView = init_Album(session['ALBUM'], session["album_content"], session["album_view"])
        print(AlbumView.datatable_show.table)
        primary_key = table_definitions[TableType[session["album_content"]]]["PrimaryKey"]
        ID = AlbumView.datatable_show.table.loc[ix, primary_key]
        session["content_content"] = session["album_content"]
        IX_show = AlbumView.datatable.table.index[
            AlbumView.datatable.table[primary_key] == ID
        ][0]
        session['content_view']["IX_show"] = IX_show
        return "/content"
    elif any(c is not None for c in n_clicks_list_timeline):
        ix = ctx.triggered_id["index"]
        TimelineView = init_Timeline(
            session['timeline_content'],
            session["timeline_view"],
        )
        if TimelineView.datatable_show.table_type.name == TableType.ALBUM.name:
            id_album = TimelineView.datatable_show.table.loc[ix, "ID_ALBUM"]
            session["album_content"] = TimelineView.datatable_show.table.loc[ix, "CONTENT_TYPE"]
            session['ALBUM']["ID_ALBUM"] = id_album
            session['album_view'] = {"IX_PHOTO": [None], "IX_PHOTO_PAGE": [None]}
            return "/album"
        elif TimelineView.datatable_show.table_type.name == TableType.MESSAGE.name:
            session["content_content"] = TableType.MESSAGE.name
            id_message = TimelineView.datatable_show.table.loc[ix, "ID_MESSAGE"]
            session['content_view']["ID_MESSAGE"] = id_message
            return "/content"
        elif TimelineView.datatable_show.table_type.name == TableType.NOTE.name:
            session["content_content"] = TableType.NOTE.name
            id_message = TimelineView.datatable_show.table.loc[ix, "ID_NOTE"]
            session['content_view']["ID_NOTE"] = id_message
            return "/content"
    elif any(c is not None for c in n_clicks_list_table):
        ix = ctx.triggered_id["index"]
        TableView = init_Table(session['table_content'])
        if TableView.datatable.table_type.name == TableType.FILM.name:
            id_film = TableView.datatable.table.loc[ix, "ID_FILM"]
            session["content_content"] = session['table_content']
            session['FILM']["ID_FILM"] = id_film
            session['content_view'] = {"ID_FILM": id_film}
            return "/content"
        elif TableView.datatable.table_type.name == TableType.DOCUMENT_COLLECTION.name:
            id_document_collection = TableView.datatable.table.loc[ix, "ID_DOCUMENT_COLLECTION"]
            session['DOCUMENT_COLLECTION'] = {"ID_DOCUMENT_COLLECTION": id_document_collection}
            session['table_content'] = TableType.DOCUMENT.name
            return "/table"
        elif TableView.datatable.table_type.name == TableType.DOCUMENT.name:
            session["content_content"] = TableType.DOCUMENT.name
            session['content_view']["CHAPTER"] = TableView.datatable.table["CHAPTER"].unique()[ix]
            session['content_view']["IX_show"] = 0
            return "/content"



