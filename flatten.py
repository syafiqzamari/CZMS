import json

# Configuration
INPUT_FILE = 'exportedLabelStudio.json'  # Change to your exported filename
OUTPUT_FILE = 'training_ready.json'

def flatten_label_studio_export(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    processed_data = []
    skipped_tasks = 0

    for task in data:
        # 1. Ensure there is at least one annotation
        if not task.get('annotations') or len(task['annotations']) == 0:
            skipped_tasks += 1
            continue
        
        try:
            # 2. Extract the neutral text you typed in the TextArea
            # We look for the result that came from our 'neutral_input' name
            annotation_results = task['annotations'][0]['result']
            neutral_text = ""
            
            for res in annotation_results:
                if res.get('from_name') == 'neutral_input':
                    neutral_text = res['value']['text'][0]
                    break
            
            # 3. Get the original styled output from the data object
            styled_text = task['data']['output']
            instruction = task['data'].get('instruction', "Rewrite the input in the messaging style of the user.")

            # 4. Only append if we actually found a label (don't train on empty strings)
            if neutral_text and neutral_text != "TODO: GENERATE_NEUTRAL_VERSION":
                processed_data.append({
                    "instruction": instruction,
                    "input": neutral_text,
                    "output": styled_text
                })
            else:
                skipped_tasks += 1

        except (KeyError, IndexError) as e:
            print(f"Skipping task {task.get('id')}: format error {e}")
            skipped_tasks += 1

    # Save the flattened JSON
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(processed_data, f, indent=4, ensure_ascii=False)

    print(f"--- Processing Complete ---")
    print(f"Total pairs created: {len(processed_data)}")
    print(f"Tasks skipped (unlabeled): {skipped_tasks}")
    print(f"Saved to: {output_path}")

if __name__ == "__main__":
    flatten_label_studio_export(INPUT_FILE, OUTPUT_FILE)