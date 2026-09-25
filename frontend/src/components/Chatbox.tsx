import MicIcon from '@mui/icons-material/Mic';
import AddCircleIcon from '@mui/icons-material/AddCircle';
import ArrowCircleRightIcon from '@mui/icons-material/ArrowCircleRight';

const Chatbox = () => {
  return (
    <>
    <div className="h-40 w-200 bg-[#B6B6B6] m-auto rounded-2xl pointer-events-auto z-15">
      {/* Text input */}
      <textarea className="h-35 w-180 resize-none rounded-2xl p-4 text-black" placeholder="What would you like to build">

      </textarea>
      {/* <ArrowCircleRightIcon /> */}
      <AddCircleIcon fontSize='large'/>
      {/* Voice input */}
      <MicIcon />
    </div>
    </>
  )
}

export default Chatbox