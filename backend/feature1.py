#This is the implementation of the first feature 

#Smart-Home Device Monitoring 

#Parent Class for  devices (general attributes)
# <<<<<<< Updated upstream
# =======

class SmartHomeDevice:
    def __init__(self, power=False, connected=False, software=False, status="stable", sound="Beep", volume=50, sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False):
        self.power = power
        self.connected= connected 
        self.software = software
        self.status = status
        self.sound = sound 
        self.volume = volume
        self.sourceip = sourceip
        self.destip = destip
        self.port = port 
        self.working = working 
    
    def has_power(self):
        if self.power == True:
            return True
        else: 
            return False
    
    def is_connected(self):
        if  self.sourceip != "XXX.XXX.XXX.XXX" and self.destip != "XXX.XXX.XXX.XXX" and self.port != 0:
            self.connected == True
            return True 
        else:
            return False

    def check_status(self):
        if self.connected == True and self.software == True and self.working == True and self.power == True:
            self.status == "stable"
            return self.status
        else:
            self.status == "unstable"
            return False
            
    def has_software(self):
        if self.software == True:
            return True
        else:
            return False
    
    def sound_on(self):
        if self.sound == True:
            return True
        else:
            return False

    def check_working(self):
        if self.sound == True and self.power == True and self.volume > 0:
            self.working == True
            return True
        else:
            self.working == False
            return False

    def stable_state(self):
        #newdevice data
            self.power = True
            self.connected = True
            self.software = True
            self.status = "stable"
            self.sound = "Beep"
            self.volume = 50
            self.sourceip = "192.168.22.100"
            self.destip = "127.231.94.8"
            self.port = 22
            self.working = True
    
    def unstable_state(self, value):
         match value:
            case 1:
                # device is completely down
                self.power = False
                self.connected = False
                self.software = False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 3000
                self.working = False
            case 2:
            #device is working but not connected to the network
                self.power = True
                self.connected = False
                self.software =True
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 80
                self.working = True
            

            case 3:
            #device is not working but it is connected to the network
                self.power = True
                self.connected = True
                self.software =False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "192.168.22.31"
                self.destip = "127.231.93.24"
                self.port = 3000
                self.working = False
            

    
 

    #follow this same format for th rest of the methods
class SmartThermo(SmartHomeDevice):
    def __init__(self, power=False, connected=False, software=False, status="stable", sound="Beep", sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False, volume=50):
        super().__init__(power=False, connected=False, software=False, status="stable", sound="Beep", sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False, volume=50)
        self.temprature = 72
        self.valid_temp = True


    def check_temp(self):
        if self.temprature <  55 or self.temprature > 85:
            self.valid_temp = False
            return False
        else:
            self.valid_temp = True
            return True

    def display_temp(self):
        print("", self.temprature, "F")
    
    def is_working(self):
        if self.valid_temp == True and self.check_working() == True:
            return True
        else:
            return False
    
    def  stable_thermo(self):
            self.power = True
            self.connected = True
            self.software =True
            self.status = "stable"
            self.sound = "Beep"
            self.volume = 50
            self.sourceip = "192.168.22.100"
            self.destip = "127.231.94.8"
            self.port = 22
            self.working = True
            self.temprature = 72
            self.valid_temp = True

    def unstable_thermo(self, value):
        match value:
            case 1:
            #device is completely down
                self.power = False
                self.connected = False
                self.software = False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 3000
                self.working = False
                self.temprature = 0
                self.valid_temp = False


            case 2:
            #device is working but not connected to the network
                self.power = True
                self.connected = False
                self.software =True
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 80
                self.working = False
                self.temprature = 72
                self.valid_temp = False
 

            case 3:
            #device is working but temperature is not valid
                self.power = True
                self.connected = True
                self.software = False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "192.168.22.17"
                self.destip = "127.231.93.10"
                self.port = 3000
                self.working = False
                self.temprature = 99
                self.valid_temp = False


class SmartDoor(SmartHomeDevice):
    def __init__(self, power=False, connected=False, software=False, status="stable", sound="Beep", sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False, volume=50):
        super().__init__(power=False, connected=False, software=False, status="stable", sound="Beep", sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False, volume=50)
        self.locked = True
        self.door = True

    def is_locked(self):
        if self.locked == True:
            return True 
        else:
            return False

    def is_closed(self):
        if self.door == True:
            return True
        else:
            return False
    
    def is_working(self):
        super().check_working()
        if self.locked == True and self.door == True and super().check_working() == True:
            return True
        else:
            return False
        

    #method to set a stable state for the smart door 
    def stable_door(self):
            self.power = True
            self.connected = True
            self.software =True
            self.status = "stable"
            self.sound = "Beep"
            self.volume = 50
            self.sourceip = "192.168.22.100"
            self.destip = "127.231.94.8"
            self.port = 22
            self.working = True
            self.locked = True
            self.door = True

     #method to set a unstable state for the smart door
    def unstable_door(self, value):
        match value:
            case 1:
            #device is completely down
                self.power = False
                self.connected = False
                self.software =False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 3000
                self.working = False
                self.locked = False
                self.door = False


            case 2:
            #device is working but not connected to the network
                self.power = True
                self.connected = False
                self.software = True
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 88
                self.working = False
                self.locked = True
                self.door = False


            case 3:
            #device is working but door is open and unlocked
                self.power = True
                self.connected = True
                self.software = False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "192.168.22.29"
                self.destip = "127.231.93.4"
                self.port = 3000
                self.working = False
                self.locked = False
                self.door = False

    # def lock_door(self):
    #     if self.locked == false:
    #         print("---Security Alert---")
    #         print("The door is open.")
    #     question = input("Would you like to lock the door? (Y/N)")
    #     if question == "Y":
    #         print ("Locking door...")
    #         self.locked = true
    #         print("The door has been locked.")
    #     else:
    #         print("The door remains unlocked. Please lock the door.")

        

class SmartCamera(SmartHomeDevice):
    def __init__(self, power=False, connected=False, software=False, status="stable", sound="Beep", sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False, volume=50):
        super().__init__(power=False, connected=False, software=False, status="stable", sound="Beep", sourceip="XXX.XXX.XXX.XXX", destip="XXX.XXX.XXX.XXX", port=8080, working=False, volume=50)
        self.capture = False
        self.motion = False
        self.focused = False 
        self.covered = False

    def is_capturing(self):
        if self.capture == True and self.covered == False and self.focused == True:
            return True 
        else:
            return False

    def has_motion(self):
        if self.motion == True:
            return True 
        else: 
            return False
    def is_focused(self):
        if self.focused == True:
            return True
        else:
            return False
    def is_covered(self):
        if self.covered == True:
            return True
        else:
            return False

    def is_working(self):
        if self.capture == True and self.motion == True and self.focused == True and super().check_working():
            return True
        else:
            return False 
    def  stable_cam(self):
            self.power = True
            self.connected = True
            self.software =True
            self.status = "stable"
            self.sound = "Beep"
            self.volume = 50
            self.sourceip = "192.168.22.100"
            self.destip = "127.231.94.8"
            self.port = 22
            self.working = True
            self.capture = True
            self.motion = True
            self.focused = True 
            self.covered = True

     #method to set a unstable state for the smart door
    def unstable_cam(self, value):
        match value:
            case 1:
            #device is completely down
                self.power = False
                self.connected = False
                self.software =False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 3000
                self.working = False
                self.capture = False
                self.motion = False
                self.focused = False 
                self.covered = False

            case 2:
            #device is working but not connected to the network
                self.power = True
                self.connected = False
                self.software =True
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "XXX.XXX.XXX.XXX"
                self.destip = "XXX.XXX.XXX.XXX"
                self.port = 88
                self.working = False
                self.working = True
                self.capture = True
                self.motion = True
                self.focused = True 
                self.covered = True


            case 3:
            #device is working but not capturing anything 
                self.power = True
                self.connected = True
                self.software =False
                self.status = "unstable"
                self.sound = None
                self.volume = 0
                self.sourceip = "192.168.22.17"
                self.destip = "127.231.93.10"
                self.port = 3000
                self.working = False
                self.working = False
                self.capture = False
                self.motion = False
                self.focused = False 
                self.covered = False
    # def capture(self):
    #     if self.is_capturing() == true:
    #         print("Starting live capture...")
    #     else:
    #         print("Camera is not responding to capture request.")

    

#Add smart device for garage door, smart light, and smart fridge 
#Flag for the state of machine (compromised vs. secure)