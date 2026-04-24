import math
from collections import namedtuple
from .meta import resolution, ORIGIN_SHIFT, TILE_SIZE

BasePoint = namedtuple('BasePoint', 'latitude longitude')


class Point(BasePoint):
    """Immutable Point class"""

    @classmethod
    def from_latitude_longitude(cls, latitude=0.0, longitude=0.0):
        """Creates a point from lat/lon in WGS84"""
        pass

    @classmethod
    def from_pixel(cls, pixel_x=0, pixel_y=0, zoom=None):
        """Creates a point from pixels X Y Z (zoom) in pyramid"""
        pass

    @classmethod
    def from_meters(cls, meter_x=0.0, meter_y=0.0):
        """Creates a point from X Y Z (zoom) meters in Spherical Mercator EPSG:900913"""
        pass

    @property
    def latitude_longitude(self):
        """Gets lat/lon in WGS84"""
        pass

    def pixels(self, zoom=None):
        """Gets pixels of the EPSG:4326 pyramid by a specific zoom, converted from lat/lon in WGS84"""
        pass

    @property
    def meters(self):
        """Gets the XY meters in Spherical Mercator EPSG:900913, converted from lat/lon in WGS84"""
        pass

    @staticmethod
    def _sign_meters(meters, pixels, zoom):
        pass


__all__ = ['Point']
