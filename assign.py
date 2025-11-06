def file_processor():
    """
    A program that reads a file, processes its content, and writes a modified version to a new file.
    Includes comprehensive error handling for various file operations.
    """
    
    print("📁 File Processor with Error Handling")
    print("=" * 40)
    
    # Get filename from user with validation
    while True:
        filename = input("\nEnter the filename to process: ").strip()
        
        if not filename:
            print("❌ Please enter a filename.")
            continue
            
        try:
            # Read the file content
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # Successfully read the file - break out of the loop
            break
            
        except FileNotFoundError:
            print(f"❌ Error: The file '{filename}' was not found.")
            print("💡 Please check the filename and try again.")
            
        except PermissionError:
            print(f"❌ Error: Permission denied to read '{filename}'.")
            print("💡 Check file permissions or try a different file.")
            
        except UnicodeDecodeError:
            print(f"❌ Error: Cannot decode '{filename}'. It might be a binary file.")
            print("💡 Try a text file instead.")
            
        except IOError as e:
            print(f"❌ I/O Error: {e}")
            print("💡 The file might be corrupted or inaccessible.")
            
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            print("💡 Please try again with a different file.")
    
    # Process the content
    print(f"\n✅ Successfully read '{filename}'")
    
    # Count words, lines, and characters
    words = content.split()
    word_count = len(words)
    line_count = content.count('\n') + 1 if content else 0
    char_count = len(content)
    
    # Convert to uppercase
    uppercase_content = content.upper()
    
    # Create output filename
    output_filename = "processed_" + filename
    
    try:
        # Write processed content to new file
        with open(output_filename, 'w', encoding='utf-8') as output_file:
            # Write header with statistics
            output_file.write("FILE PROCESSING REPORT\n")
            output_file.write("=" * 50 + "\n\n")
            output_file.write("ORIGINAL FILENAME: " + filename + "\n")
            output_file.write(f"TOTAL LINES: {line_count}\n")
            output_file.write(f"TOTAL WORDS: {word_count}\n")
            output_file.write(f"TOTAL CHARACTERS: {char_count}\n")
            output_file.write("\n" + "=" * 50 + "\n")
            output_file.write("PROCESSED CONTENT (UPPERCASE):\n")
            output_file.write("=" * 50 + "\n\n")
            output_file.write(uppercase_content)
        
        # Success message with details
        print(f"✅ Success! Processed file created: '{output_filename}'")
        print(f"📊 Processing Statistics:")
        print(f"   • Lines processed: {line_count}")
        print(f"   • Words counted: {word_count}")
        print(f"   • Characters processed: {char_count}")
        
        # Display preview of processed content
        print(f"\n📝 Preview of processed content:")
        print("-" * 30)
        lines = uppercase_content.split('\n')[:3]  # Show first 3 lines
        for i, line in enumerate(lines, 1):
            print(f"Line {i}: {line[:50]}{'...' if len(line) > 50 else ''}")
        if line_count > 3:
            print(f"... and {line_count - 3} more lines")
            
    except Exception as e:
        print(f"❌ Error writing output file: {e}")

def create_sample_file():
    """Create a sample input file for testing"""
    sample_content = """Hello! This is a sample text file for testing.
Python file handling is both powerful and easy to use.
Error handling makes our programs more robust and user-friendly.
This is the fourth line of our sample text.
And this is the fifth and final line for demonstration."""
    
    with open('sample.txt', 'w', encoding='utf-8') as file:
        file.write(sample_content)
    print("📄 Created 'sample.txt' for testing!")

# Main program
if __name__ == "__main__":
    print("🚀 File Processing System")
    print("1. Process an existing file")
    print("2. Create a sample file for testing")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == "1":
        file_processor()
    elif choice == "2":
        create_sample_file()
        print("\nNow you can run the program again and choose option 1 to process 'sample.txt'")
    else:
        print("❌ Invalid choice. Please run the program again.")