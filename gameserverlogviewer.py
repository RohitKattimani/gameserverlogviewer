log = open('gameserver_log.txt')
print('Welcome to the Game Server Log Records Viewer(GSLRV) v1.00')


itervar = input('Do you wish to view the logs? [Y/N]: ')

if itervar == 'Y':
        print('[1] Event Records\n[2] Anticheat Logs\n[3] Combat Logs\n[4] Chat Logs\n[5] Auth Logs\n[6] Server Logs\n[7] Admin Logs')
        try:
            option = int(input('Enter the index number of the logs you want to analyse (1–7): '))
            if 1 <= option <= 7:
                if option == 1:
                    print('Here are the event logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'event' in line:
                            print(line)
                if option == 2:
                    print('Here are the anticheat logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'anticheat' in line:
                            print(line)
                if option == 3:
                    print('Here are the combat logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'combat' in line:
                            print(line)
                if option == 4:
                    print('Here are the chat logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'chat' in line:
                            print(line)
                if option == 5:
                    print('Here are the authentication logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'auth' in line:
                            print(line)
                if option == 6:
                    print('Here are the server side logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'server' in line:
                            print(line)
                if option == 7:
                    print('Here are the admin action logs:')
                    for line in log:
                        line = line.rstrip()
                        if 'ADMIN' in line:
                            print(line)                    
            else:
                print('Specified logs do not exist, please try again with a number from 1 through 7')
        except ValueError:
            print('Invalid input. Please enter a number from 1 through 7')

else:
        print('Thank you for using the log book')