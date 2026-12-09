#!/bin/sh
convert favicon.jpg -fuzz 30% -fill transparent -floodfill +0+0 white -define icon:auto-resize=16,32,48 favicon.ico
