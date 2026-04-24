import math
import re
from functools import reduce
from collections import namedtuple

from .point import Point
from .meta import TILE_SIZE

BaseTile = namedtuple('BaseTile', 'tms_x tms_y zoom')


class Tile(BaseTile):
    """Immutable Tile class"""

    @classmethod
    def from_quad_tree(cls, quad_tree):
        """Creates a tile from a Microsoft QuadTree"""
        pass

    @classmethod
    def from_tms(cls, tms_x, tms_y, zoom):
        """Creates a tile from Tile Map Service (TMS) X Y and zoom"""
        pass

    @classmethod
    def from_google(cls, google_x, google_y, zoom):
        """Creates a tile from Google format X Y and zoom"""
        pass

    @classmethod
    def for_point(cls, point, zoom):
        """Creates a tile for given point"""
        pass

    @classmethod
    def for_pixels(cls, pixel_x, pixel_y, zoom):
        """Creates a tile from pixels X Y Z (zoom) in pyramid"""
        pass

    @classmethod
    def for_meters(cls, meter_x, meter_y, zoom):
        """Creates a tile from X Y meters in Spherical Mercator EPSG:900913"""
        pass

    @classmethod
    def for_latitude_longitude(cls, latitude, longitude, zoom):
        """Creates a tile from lat/lon in WGS84"""
        pass

    @property
    def tms(self):
        """Gets the tile in pyramid from Tile Map Service (TMS)"""
        pass

    @property
    def quad_tree(self):
        """Gets the tile in the Microsoft QuadTree format, converted from TMS"""
        pass

    @property
    def google(self):
        """Gets the tile in the Google format, converted from TMS"""
        pass

    @property
    def bounds(self):
        """Gets the bounds of a tile represented as the most west and south point and the most east and north point"""
        pass


__all__ = ['Tile']
