// import MicIcon from '@mui/icons-material/Mic';
// import AddCircleIcon from '@mui/icons-material/AddCircle';
import ArrowCircleRightIcon from '@mui/icons-material/ArrowCircleRight';
import { useState, useEffect, useRef } from 'react';

interface ChatProps {
  disabled?: boolean;
  onSubmit: (answer: string) => void;
  initial?: string;
  placeholder?: string;
}

const Chatbox = ({ disabled, onSubmit, initial = "", placeholder = "What would you like to build? Type your answer and response..." }: ChatProps) => {
  const [answer, setAnswer] = useState(initial);

  const handleSend = () => {
    if (!answer.trim()) {
      return;
    }
    
    onSubmit(answer);
    setAnswer("");
  }

  useEffect(() => {
    setAnswer(initial)
  }, [initial])

  // texbox autogrow and adjustments
  const growRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    const grow = growRef.current

    if (!grow) {
      return;
    }

    grow.style.height = "auto";
    grow.style.height = `${Math.min(grow.scrollHeight, 500)}px`;

  }, [answer])

  return (
    <>
    <div className="w-full max-w-6xl bg-[#B6B6B6] m-auto rounded-2xl pointer-events-auto z-15">
      {/* Text input */}
      <div className='flex flex-1 gap-3'>
        <textarea 
        value={answer} 
        rows={4}
        ref={growRef}
        className="flex-1 w-full resize-none outline-none rounded-2xl p-4 text-black overflow-y-auto" 
        placeholder={placeholder}
        onChange={(e) => setAnswer(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            handleSend();
          }
        }}
        >

        </textarea>
        <button type="button" onClick={handleSend} disabled={disabled} aria-label="Send input" className="flex h-9 w-9 m-3 shrink-0 items-center justify-center rounded-full cursor-pointer text-white hover:text-black">
          <ArrowCircleRightIcon fontSize='large'/>
        </button>
      </div>

      {/* <div className='flex justify-end items-center gap-3 mr-3 mt-2'>
        <button type="button" aria-label="Audio input" className="cursor-pointer hover:text-black">
          <MicIcon fontSize='large'/>
        </button>
        <button type="button" aria-label="Attachment input" className="flex h-9 w-9 items-center rounded-full cursor-pointer text-white hover:text-black">
          <AddCircleIcon fontSize='large'/>
        </button>
      </div> */}
      {/* Voice input */}
    </div>
    </>
  )
}

export default Chatbox