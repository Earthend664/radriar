import re, sys

def loadWordlist(file_path): # Loads a file as a list into memory, removing newlines and white-spaces
	with open(file_path, 'r') as f:
		output = []
		for line in f:
			output.append(line.strip())
	return output

def printlist(list):
	for i in list:
		print(i)

def extract(pattern, string): # Returns the first string matching a regex
	search = re.search(pattern, string)
	target = search.group
	return target


def breakdownURI(uri): # Takes a uri and returns a dictionary object with the protocol, domain, and path.
	protocol = "https://" if "https://" in uri else "http://"
	uri = uri.replace(protocol, "")
	uri  = uri.partition("/")
	domain = uri[0]
	path = uri[1] + uri[2]

	output = {
		"protocol": protocol,
		"domain": domain,
		"path": path
	}
	return output


def replacePrevious(string):
	sys.stdout.write("\033[F\033[K")
	sys.stdout.flush()
	print(string)


def wipePreviousX(n):
	for i in range(n):
		sys.stdout.write("\033[F\033[K")
		sys.stdout.flush()


def convert_int_sequence_string_to_integers_list(*num_strings, verbose=False):
    output = []
    for num_string in num_strings:
        # Handle if we are supplied with a string list of sequences:
        if "," in num_string:
            collection = num_string.split(',')
        else:
            collection = [num_string]
        for sequence in collection:
            if not "-" in sequence: # If there is no dash, we assume that this is a standalone integer
                try:
                    integer = int(sequence)
                    output.append(integer)
                except:
                    if verbose:
                        infoPrint(f"ERROR: Could not convert \"{sequence}\" to integer", colour=RED)
                    continue
            else:
                try:
                    start, finish = sequence.split("-")
                    start = int(start)
                    finish = int(finish)
                except:
                    if verbose:
                        infoPrint(f"ERROR: Could not convert \"{sequence}\"", colour=RED)
                    continue
                output += [i for i in range(start, finish+1)]
    return output


regexes = {
	"ip": r'([1-2]{0,1}[0-9]{0,1}[0-9]\.){3}[1-2]{0,1}[0-9]{0,1}[0-9]',
	"email": r'[a-zA-Z0-9\-_\.]+@[^\.]+\.[a-z]{1,3}(\.[a-z]{1,3}){0,1}',
	"url": r'(https|http)+://[^\.\n]+(\.[a-z]+)+/([^/\n]+/{0,1})*',
	"subnet": r'([1-2]{0,1}[0-9]{0,1}[0-9]\.){3}[1-2]{0,1}[0-9]{0,1}[0-9]/[1-3]{0,1}[0-9]'
}
