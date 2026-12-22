## I/O interface

The I/O Interface provides a simple means of connection to Water Linked products. It provides power and connection interfaces for Water Linked sensors during development.

It utilizes the Molex Micro-Fit 3.0 power connector (Part number: 436500228). Female connectors are listed under [Mates with Part(s)](https://www.molex.com/en-us/products/part-detail/436500228#mates-with-use-with).

There currently exist multiple revisions of the I/O Interface. Revision 2 and 3 are electrically identical. Revision 4 has an integrated USB-to-UART interface and a micro USB port. Revision 6 has upgraded connection options, including screw terminals and RS-232.

I/O interfaces have the part number WL-31014-X, where X is the revision number.

### Revision 6

*Image: I/O Interface Revision 6 with the connectors and the solder bridge SB1 marked*

Dimensions: 50.6 x 47 x 18.6 mm (Width x Height x Thickness)

| Connector                                      | Function | Comment                                                          |
| ---------------------------------------------- | -------- | ---------------------------------------------------------------- |
| RJ45 (8P8C)                                    | Ethernet | 10/100 BASE T                                                    |
| Screw Terminal or CONN HEADER VERT 3POS 2.54MM | RS 232   |                                                                  |
| CONN HEADER VERT 3POS 2.54MM                   | UART     | Cut SB1 open first, see [below](#cut-sb1-to-use-the-uart-header) |
| Molex Micro Fit 3.0 or 5 mm Screw Terminal     | Power    | 10 to 30 VDC                                                     |

### Cut SB1 to use the UART header

The UART header is for products with a 3.3 V UART serial interface, such as the DVL A50 and DVL A125. To use it, you must first cut the solder bridge SB1 open. SB1 is the round pad between the product terminal block and the UART header, marked in the drawing above.

SB1 is closed when the board is delivered. It connects the RS-232 transceiver on the board to the Rx line of the product terminal block. The transceiver drives this line all the time. With SB1 closed, a device on the UART header can read data from the product on the Tx pin, but what it sends on the Rx pin does not reach the product.

To cut SB1 open:

1. Disconnect the power from the board.
1. Cut through the middle of SB1 with a sharp knife, between its two halves.
1. Check with a multimeter that the two halves are no longer connected.

After the cut, the Rx pin of the RS-232 connector is no longer connected to the product. To use RS-232 again, join the two halves of SB1 with solder.

Leave SB1 closed if you only use Ethernet or RS-232.
