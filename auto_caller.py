#!/usr/bin/env python3
"""
AUTOMATED PHONE CALLING SYSTEM
A beginner-friendly script to make automated phone calls at scheduled intervals
Author: AI Assistant
Version: 1.0
"""

import schedule  # For scheduling tasks
import time  # For time delays
from datetime import datetime  # For working with dates and times
from twilio.rest import Client  # Twilio API for making calls
import os  # For environment variables
from dotenv import load_dotenv  # For loading .env file
import logging  # For creating log files

# Load environment variables from .env file
load_dotenv()

class AutomatedPhoneCaller:
    """
    This class handles all the phone calling functionality.
    Think of it as a robot assistant that makes calls for you!
    """
    
    def __init__(self):
        """
        Initialize the calling system (like turning on the robot)
        This runs once when we start the program
        """
        
        # Set up logging (this creates a diary of what happens)
        self.setup_logging()
        
        # STEP 1: Get your Twilio credentials (like your username and password)
        # These come from the .env file for security
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')  # Your Twilio phone
        self.target_phone = os.getenv('TARGET_PHONE_NUMBER')  # Who to call
        
        # STEP 2: Check if credentials exist
        if not all([self.account_sid, self.auth_token, self.twilio_phone, self.target_phone]):
            self.logger.error("❌ Missing credentials! Please check your .env file")
            raise ValueError("Missing required credentials in .env file")
        
        # STEP 3: Connect to Twilio (like logging into your email)
        try:
            self.client = Client(self.account_sid, self.auth_token)
            self.logger.info("✅ Successfully connected to Twilio!")
        except Exception as e:
            self.logger.error(f"❌ Failed to connect to Twilio: {e}")
            raise
        
        # STEP 4: Set up calling rules (when and how often to call)
        self.setup_calling_rules()
        
        # STEP 5: Initialize counters (keep track of calls)
        self.calls_made_today = 0
        self.total_calls_made = 0
        
    def setup_logging(self):
        """
        Creates a log file to track everything that happens
        Like a diary for the program
        """
        # Create logs folder if it doesn't exist
        if not os.path.exists('logs'):
            os.makedirs('logs')
        
        # Set up the logger
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s | %(levelname)s | %(message)s',
            handlers=[
                # Save to file
                logging.FileHandler(f'logs/calls_{datetime.now().strftime("%Y%m%d")}.log'),
                # Also print to screen
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def setup_calling_rules(self):
        """
        Define the rules for when calls can be made
        Like setting office hours for the robot
        """
        # When to start calling (24-hour format)
        self.start_hour = 9  # 9:00 AM
        self.end_hour = 20   # 8:00 PM
        
        # Maximum calls per day (safety limit)
        self.max_calls_per_day = 10
        
        # Days when NOT to call (0=Monday, 6=Sunday)
        self.no_call_days = [6]  # Don't call on Sundays
        
        # The message to say during the call
        self.call_message = "Hello! This is your automated reminder. Have a great day!"
        
        self.logger.info(f"📋 Calling Rules Set:")
        self.logger.info(f"   • Hours: {self.start_hour}:00 to {self.end_hour}:00")
        self.logger.info(f"   • Max calls per day: {self.max_calls_per_day}")
        self.logger.info(f"   • No calls on: Sundays")
    
    def is_good_time_to_call(self):
        """
        Checks if it's appropriate to make a call right now
        Returns True if OK to call, False if not
        """
        now = datetime.now()
        current_hour = now.hour
        current_day = now.weekday()
        
        # CHECK 1: Is it Sunday? (or other blocked days)
        if current_day in self.no_call_days:
            self.logger.info("🚫 Not calling - It's a no-call day")
            return False
        
        # CHECK 2: Is it too early or too late?
        if current_hour < self.start_hour:
            self.logger.info(f"😴 Too early to call (before {self.start_hour}:00)")
            return False
        
        if current_hour >= self.end_hour:
            self.logger.info(f"🌙 Too late to call (after {self.end_hour}:00)")
            return False
        
        # CHECK 3: Have we made too many calls today?
        if self.calls_made_today >= self.max_calls_per_day:
            self.logger.info(f"📵 Daily limit reached ({self.max_calls_per_day} calls)")
            return False
        
        # All checks passed!
        return True
    
    def make_phone_call(self):
        """
        This is the main function that actually makes the phone call
        It's like pressing the 'call' button on your phone
        """
        self.logger.info("📞 Attempting to make a call...")
        
        # First, check if it's OK to call
        if not self.is_good_time_to_call():
            return False
        
        try:
            # Create the call using Twilio
            # TwiML is a special language that tells Twilio what to do
            twiml_instructions = f'''
            <Response>
                <Say voice="alice" language="en-US">
                    {self.call_message}
                </Say>
                <Pause length="2"/>
                <Say voice="alice" language="en-US">
                    Press 1 to confirm receipt of this message.
                </Say>
                <Gather numDigits="1" timeout="5">
                    <Say>Please press 1 to confirm.</Say>
                </Gather>
            </Response>
            '''
            
            # Make the actual call
            call = self.client.calls.create(
                twiml=twiml_instructions,
                to=self.target_phone,      # Who we're calling
                from_=self.twilio_phone,    # Our Twilio number
                status_callback_events=['completed', 'failed', 'busy', 'no-answer']
            )
            
            # Success! Update our counters
            self.calls_made_today += 1
            self.total_calls_made += 1
            
            self.logger.info(f"✅ Call initiated successfully!")
            self.logger.info(f"   • Call ID: {call.sid}")
            self.logger.info(f"   • To: {self.target_phone}")
            self.logger.info(f"   • Calls today: {self.calls_made_today}/{self.max_calls_per_day}")
            self.logger.info(f"   • Total calls made: {self.total_calls_made}")
            
            return True
            
        except Exception as error:
            # Something went wrong
            self.logger.error(f"❌ Failed to make call: {error}")
            self.logger.error(f"   Tip: Check your Twilio balance and credentials")
            return False
    
    def reset_daily_counter(self):
        """
        Resets the daily call counter at midnight
        Like starting a new page in a diary
        """
        self.calls_made_today = 0
        self.logger.info("🔄 Daily counter reset - New day started!")
    
    def show_status(self):
        """
        Shows the current status of the system
        Like a dashboard for your calling robot
        """
        now = datetime.now()
        status = f"""
        ╔════════════════════════════════════════╗
        ║       AUTOMATED CALLER STATUS          ║
        ╠════════════════════════════════════════╣
        ║ Current Time: {now.strftime('%Y-%m-%d %H:%M:%S')}
        ║ Calls Today: {self.calls_made_today}/{self.max_calls_per_day}
        ║ Total Calls: {self.total_calls_made}
        ║ Target Number: {self.target_phone}
        ║ Next Call: In 1 hour (if within hours)
        ╚════════════════════════════════════════╝
        """
        print(status)
    
    def run(self):
        """
        Starts the automated calling system
        This is the main loop that keeps everything running
        """
        self.logger.info("🚀 Starting Automated Phone Calling System")
        self.logger.info(f"📱 Will call {self.target_phone} every hour")
        
        # Show initial status
        self.show_status()
        
        # SCHEDULE SETUP
        # Tell the schedule what to do and when
        
        # Schedule: Make a call every hour
        schedule.every().hour.do(self.make_phone_call)
        
        # Schedule: Reset counter at midnight
        schedule.every().day.at("00:00").do(self.reset_daily_counter)
        
        # Schedule: Show status every 30 minutes
        schedule.every(30).minutes.do(self.show_status)
        
        # Optional: Make first call immediately
        self.logger.info("📞 Making initial call...")
        self.make_phone_call()
        
        # THE MAIN LOOP
        # This keeps running forever until you stop it
        self.logger.info("⏰ Scheduler is running... Press Ctrl+C to stop")
        
        while True:
            try:
                # Check if any scheduled tasks need to run
                schedule.run_pending()
                
                # Wait 30 seconds before checking again
                # (This saves computer resources)
                time.sleep(30)
                
            except KeyboardInterrupt:
                # User pressed Ctrl+C to stop
                self.logger.info("👋 Stopping system - Goodbye!")
                break
            except Exception as e:
                # Something unexpected happened
                self.logger.error(f"⚠️ Unexpected error: {e}")
                time.sleep(60)  # Wait a minute before continuing


def main():
    """
    The main function that starts everything
    This is where the program begins
    """
    print("""
    ╔═══════════════════════════════════════════════╗
    ║     AUTOMATED PHONE CALLING SYSTEM v1.0      ║
    ║         Powered by Twilio & Python            ║
    ╚═══════════════════════════════════════════════╝
    """)
    
    try:
        # Create and start the caller
        caller = AutomatedPhoneCaller()
        caller.run()
        
    except KeyboardInterrupt:
        print("\n👋 Program stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your configuration and try again")


# This is where Python starts running the code
if __name__ == "__main__":
    main()
