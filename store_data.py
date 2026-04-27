import serial
import csv
import time
import sys


def read_from_uart(port='/dev/cu.usbmodem144303', baudrate=9600):
    # Open the serial connection

    # Open files for writing
    ir_file = open("/Users/wancenglv/Desktop/ir_data.csv", "w", newline='')
    red_file = open("/Users/wancenglv/Desktop/red_data.csv", "w", newline='')

    ir_writer = csv.writer(ir_file)
    red_writer = csv.writer(red_file)

    ir_writer.writerow(['ir_data'])
    red_writer.writerow(['red_data'])

    # ir_writer.writerow([line[3:]])


    is_ir = None

    with serial.Serial(port, baudrate, timeout=5) as ser:
        buffer = []  # Store the received data
        try:
            line = ser.readline()  # Skip the first character
            line = ser.readline()  # Skip the first character

            print("first data skipped")
            # line = ser.readline().decode('utf-8').strip()
            # while line != "ir" or line != "red":
            #     line = ser.readline().decode('utf-8').strip()
            #     print("skipped waiting for ir or red data")
            while True:
                data = ser.readline()  # Read a line of data from the UART
                if data:
                    try:
                        received = data.decode('utf-8').strip()
                        # print(received)
                    except UnicodeDecodeError:
                        print("A UnicodeDecodeError occurred. Skipping this line.")
                        continue

                    if (received  == 'ir'):
                        is_ir = True
                        #read next line
                        continue

                    elif (received  == 'red'):
                        is_ir = False
                        continue

                    else:

                        if is_ir != None:
                        
                            buffer.append(int(received))  # Append the received data to the buffer
                            
                            if len(buffer) == 3:
                                # print(buffer)
                            
                                data1 = buffer[0]
                                data2 = buffer[1]
                                data3 = buffer[2]

                                concatenated_data = ((data1 << 16) | (data2 << 8) | data3)&0x3ffff

                                # print(f"Concatenated Data: {concatenated_data}")

                                if (is_ir):
                                    #save data into ir
                                    ir_writer.writerow([concatenated_data])
                                else:
                                    red_writer.writerow([concatenated_data])



                                buffer = []  # Reset the buffer
                        else:
                            continue  # Print the received data (assuming it's ASCII text)
        except KeyboardInterrupt:
            print("Stopped reading from UART.")
            ser.close()
            ir_file.close()
            red_file.close()

        except UnicodeDecodeError:
            print("A UnicodeDecodeError occurred. Skipping this line.")

if __name__ == "__main__":
    read_from_uart()



# # Open serial port
# ser = serial.Serial('/dev/cu.usbmodem144303', 9600)  # Update with your port and baud rate
# count = 0;

# # Open files for writing
# ir_file = open("/Users/wancenglv/Desktop/ir_data.csv", "w", newline='')
# red_file = open("/Users/wancenglv/Desktop/red_data.csv", "w", newline='')

# ir_writer = csv.writer(ir_file)
# red_writer = csv.writer(red_file)

# ir_writer.writerow(['ir_data'])
# red_writer.writerow(['red_data'])
# print("ready to receive")
# try:
#     line = ser.read(1)  # Skip the first character
#     print("hello")
#     start = time.time()
#     while True:
#         try:
#             # Read a line from the UART
#             line = ser.read(1) 
#             count +=1
#         except UnicodeDecodeError:
#             print("A UnicodeDecodeError occurred. Skipping this line.")
#             continue

#         # # Write to the appropriate file
#         # if line.startswith('ir:'):
#         #     ir_writer.writerow([line[3:]])
#         #     print(line[3:])
#         # elif line.startswith('red:'):
#         #     red_writer.writerow([line[4:]])
#         # if (count == 500):
#         #     end = time.time()
#         #     print("time: "+ str(end-start))
#         #     print("rate per second: "+str(count/(end-start)))
#         #     sys.exit()
#         print(count+line+'\n')

# finally:
#     # Close the files when done
#     ir_file.close()
#     red_file.close()
#     ser.close()
