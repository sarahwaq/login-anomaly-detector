# Feature Ideas
The following are candidate features for the login anomaly model, based on 
exploring a sample of the RBA dataset.

## Time since previous attempt
- Comes from: Login Timestamp, User ID
- Type: needs history
- Why it might show a suspicious login: if a user is attempting to 
  log in faster than they can type, it may be a sign of brute force 
  or credential stuffing.

## Failed logins in a short window
- Comes from: Login Timestamp, Login Successful, User ID
- Type: needs history
- Why it might show a suspicious login: if a user has too many
  failed logins in a short amount of time, it could also point
  to a sign of brute forcing.

## New country for this user
- Comes from: Country, User ID
- Type: needs history
- Why it might show a suspicious login: if a user always logs in from Norway and
  suddenly logs in from somewhere else, someone may have stolen their password.

## IP country vs Round-Trip Time (RTT) mismatch
- Comes from: Country, Round-Trip Time, User ID
- Type: needs history
- Why it might show a suspicious login: if a user's IP is listed as Norway but
  RTT is much higher than Norway logins usually are, someone could be trying to
  hide their real location behind a VPN or proxy.

## Known attacker IP
- Comes from: Is Attack IP
- Type: label only (not a model input)
- Why it might show a suspicious login: if a user's IP is on the list 
  of known attacker IPs, then it could be a hacker trying to get in.

## Device Type
- Comes from: Device Type
- Type: rule (bot) + model input (other values)
- Why it might show a suspicious login: if a user attempts to log in from
  a device listed as 'bot', a hacker may be attempting to log in.

## Findings so far
Sample: the first 100,000 rows (not random).

Attack IP counts: 9,698 [9.70%]
Takeover count: 2
Number of users: 41,500

The number of flagged account takeovers is too rare in this sample to test the model on.
Timestamps show this sample size is within a window of about 28.5 hours, 3 Feb 12:43 to 4 Feb 17:14, 2020.

About 35% of the logins in the sample come from one user in roughly one day, which 
seems automated. The average number of logins per user is 2.41, which may be skewed by
that one user. There are missing values for the Round-Trip Time,
Region, City and Device Type columns.

## More on the features:

Known Attacker IP - In this project, this is a label just to check the model. 
This is because the dataset README only says the IP appears in a known attacker 
data set. It doesn't say which one or how reliable it is. In a real deployment, 
ideally a known attacker IP list comes from a reputable and reliable source, 
in which case this would be a fixed check that flags a login on its own.

Device Type - I have chosen to make this a rule that for any device listed
as 'bot', it automatically flags as suspicious. Device = unknown is treated 
as its own category so the model still scores the login, and the system logs 
a warning about the missing device information. This warning 
belongs in the API, where logins come in. An unknown device might 
also be suspicious, since attackers can fake or remove the 
user agent.

## Current Open Questions 

1. Device Type can be either 'unknown' or be a missing value.
Do they both mean the same thing? 

Running print(df['Device Type'].value_counts(dropna=False)) shows
the number of rows where device type = unknown is 59, 
device type = bot is 51, and where the values are missing is 7.

2. Credential stuffing hits many accounts from one IP. Therefore,
should I count failed logins per user, or per IP?

3. Should I compare RTT against a user's history, 
or against all users from that country?

4. RTT also has some missing values.
How should this be dealt with? 

5. How do I take a sample spread across the whole year 
instead of the first 100,000 rows?
