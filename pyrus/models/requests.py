from datetime import datetime
from . import entities
from . import constants


class FormRegisterRequest:
    """
        FormRegisterRequest
        
        Args:
            steps (:obj:`list` of :obj:`int`, optional): List of step numbers. Only tasks on the specified steps will be returned
            include_archived (:obj:`bool`, optional): Flag indicating if we need to include archived tasks to the response. False by default
            filters (:obj:`list` of :obj:`models.entities.FormRegisterFilter`, optional): List of form field filters
            modified_before (:obj:`datetime`, optional): Include only tasks that were modified before specified date
            modified_after (:obj:`datetime`, optional): Include only tasks that were modified after specified date
            closed_before (:obj:`datetime`, optional): Include only tasks that were closed before specified date
            closed_after (:obj:`datetime`, optional): Include only tasks that were closed after specified date
            created_before (:obj:`datetime`, optional): Include only tasks that were created before specified date
            created_after (:obj:`datetime`, optional): Include only tasks that were created after specified date
            field_ids (:obj:`list` of :obj:`int`, optional): List of field ids. Only specified fields will be returned in the response. Order is preserved
            format (:obj:`str`, optional): Response format (json/csv). json by default
            delimiter (:obj:`str`, optional): Csv delimiter. Applicable only for csv format
            simple_format (:obj:`bool`, optional): Returns csv in simple for parsing format. Applicable only for csv format
            encoding (:obj:`str`, optional): Response encoding. Applicable only for csv format
            task_ids (:obj:`list` of :obj:`int`, optional): Include only tasks from task_ids list
            item_count (:obj:`int`, optional): Max count of tasks (item_count > 0 & item_count <= 20000)
            due_filter (:obj:`str` or :obj:`list` of :obj:`int`, optional): Task due filter. (overdue/overdue_on_step/past_due/list of overdue_steps)
            sort (:obj:`models.entities.FormRegisterSort`, optional): Sort, currently only works by task Ids.
            include_text (:obj:`str`, optional): Include only tasks containing the text (full-text search, up to 300 characters)
    """

    def __init__(self, steps=None, include_archived=None, filters=None, modified_before=None, modified_after=None,
                 field_ids=None, format=None, delimiter=None, simple_format=None, encoding=None,
                 closed_before=None, closed_after=None, created_before=None, created_after=None, task_ids = None, item_count = None, due_filter=None,
                 sort=None, include_text=None):

        if steps:
            if not isinstance(steps, list):
                raise TypeError('steps must be a list of int')
            for item in steps:
                if not isinstance(item, int):
                    raise TypeError('steps must be a list of int')
            self.steps = steps
            
        if task_ids:
            if not isinstance(task_ids, list):
                raise TypeError('task_ids must be a list of int')
            for item in task_ids:
                if not isinstance(item, int):
                    raise TypeError('task_ids must be a list of int')
            self.task_ids = task_ids

        if include_archived:
            if not isinstance(include_archived, bool):
                raise TypeError('include_archived must be bool')
            self.include_archived = include_archived

        if modified_before:
            self.modified_before = _date_to_str(modified_before, 'modified_before')
        if modified_after:
            self.modified_after = _date_to_str(modified_after, 'modified_after')
        if closed_before:
            self.closed_before = _date_to_str(closed_before, 'closed_before')
        if closed_after:
            self.closed_after = _date_to_str(closed_after, 'closed_after')
        if created_before:
            self.created_before = _date_to_str(created_before, 'created_before')
        if created_after:
            self.created_after = _date_to_str(created_after, 'created_after')

        if filters:
            if not isinstance(filters, list):
                raise TypeError('filters must be a list of entities.BaseFilter')
            for fltr in filters:
                if not isinstance(fltr, entities.BaseFilter):
                    raise TypeError('filters must be a list of entities.BaseFilter')
                if isinstance(fltr, entities.FormRegisterFilter):
                    if fltr.operator == 'equals':
                        setattr(self, 'fld{}'.format(fltr.field_id), fltr.values)
                    if fltr.operator == 'greater_than':
                        setattr(self, 'fld{}'.format(fltr.field_id), 'gt{}'.format(fltr.values))
                    if fltr.operator == 'less_than':
                        setattr(self, 'fld{}'.format(fltr.field_id), 'lt{}'.format(fltr.values))
                    if fltr.operator == 'range':
                        setattr(self, 'fld{}'.format(fltr.field_id), 'gt{},lt{}'.format(*fltr.values))
                    if fltr.operator == 'is_in':
                        setattr(self, 'fld{}'.format(fltr.field_id), ",".join(str(x) for x in fltr.values))
                    if fltr.operator == 'is_empty':
                        setattr(self, 'fld{}'.format(fltr.field_id), 'empty')
                    if fltr.operator == 'exists':
                        setattr(self, 'fld{}'.format(fltr.field_id), '*')
                if isinstance(fltr, entities.FormRegisterTaskIdFilter):
                    if fltr.operator == 'equals':
                        setattr(self, 'id', fltr.values)
                    if fltr.operator == 'greater_than':
                        setattr(self, 'id', 'gt{}'.format(fltr.values))
                    if fltr.operator == 'less_than':
                        setattr(self, 'id', 'lt{}'.format(fltr.values))
                    if fltr.operator == 'range':
                        setattr(self, 'id', 'gt{},lt{}'.format(*fltr.values))
                    if fltr.operator == 'is_in':
                        setattr(self, 'id', ",".join(str(x) for x in fltr.values))


        if field_ids:
            if not isinstance(field_ids, list):
                raise TypeError('field_ids must be a list of int')
            for field_id in field_ids:
                if not isinstance(field_id, int):
                    raise TypeError('field_ids must be a list of int')
            self.field_ids = field_ids

        if format:
            if not isinstance(format, str):
                raise TypeError('format must be an instance of str')
            if format != "json" and format != "csv":
                raise TypeError('format must "json" or "csv"')
            self.format = format

        if delimiter:
            if not isinstance(delimiter, str):
                raise TypeError('delimiter must be a string')
            self.delimiter = delimiter

        if simple_format:
            if not isinstance(simple_format, bool):
                raise TypeError('simple_format must be a bool')
            self.simple_format = simple_format

        if encoding:
            if not isinstance(encoding, str):
                raise TypeError('encoding must be a string')
            self.encoding = encoding
        
        if item_count:
            if not isinstance(item_count, int):
                raise TypeError("item_count must be int")
            self.item_count = item_count

        if due_filter:
            if not (isinstance(due_filter, list) or due_filter in ['overdue', 'overdue_on_step', 'past_due']):
                raise TypeError('due_filter has a wrong type')
            
            if (due_filter in ['overdue', 'overdue_on_step', 'past_due']):
                self.due_filter = due_filter
            elif isinstance(due_filter, list):
                due_settings = { 'overdue_steps': due_filter }
                self.due_filter = due_settings
        
        if sort:
            if not isinstance(sort, entities.FormRegisterSort):
                raise TypeError("sort must be entities.FormRegisterSort")
            if sort.type != 'id':
                raise TypeError('only sorting by task id is supported')
            setattr(self, 'sort', sort.type)

        if include_text:
            if not isinstance(include_text, str):
                raise TypeError('include_text must be a string')
            self.include_text = include_text

class TaskListRequest:
    """
        TaskListRequest
        
        Args:
            include_archived (:obj:`bool`, optional): Flag indicating if we need to include archived tasks to the response. False by default
            modified_before (:obj:`datetime`, optional): Include only tasks that were modified before specified date
            modified_after (:obj:`datetime`, optional): Include only tasks that were modified after specified date
            closed_before (:obj:`datetime`, optional): Include only tasks that were closed before specified date
            closed_after (:obj:`datetime`, optional): Include only tasks that were closed after specified date
            created_before (:obj:`datetime`, optional): Include only tasks that were created before specified date
            created_after (:obj:`datetime`, optional): Include only tasks that were created after specified date
            item_count (:obj:`int`, optional): Max count of tasks
    """

    def __init__(self, include_archived=None,
                modified_before=None, modified_after=None,
                closed_before=None, closed_after=None,
                created_before=None, created_after=None,
                item_count=200):
     
        if include_archived:
            if not isinstance(include_archived, bool):
                raise TypeError('include_archived must be bool')
            self.include_archived = 'y' if include_archived else None
        if modified_before:
            if not isinstance(modified_before, datetime):
                raise TypeError("modified_before must be datetime")
            self.modified_before = _date_to_str(modified_before, 'modified_before')
        if modified_after:
            if not isinstance(modified_after, datetime):
                raise TypeError("modified_after must be datetime")
            self.modified_after = _date_to_str(modified_after, 'modified_after')
        if closed_before:
            if not isinstance(closed_before, datetime):
                raise TypeError("closed_before must be datetime")
            self.closed_before = _date_to_str(closed_before, 'closed_before')
        if closed_after:
            if not isinstance(closed_after, datetime):
                raise TypeError("closed_after must be datetime")
            self.closed_after = _date_to_str(closed_after, 'closed_after')
        if created_before:
            if not isinstance(created_before, datetime):
                raise TypeError("created_before must be datetime")
            self.created_before = _date_to_str(created_before, 'created_before')
        if created_after:
            if not isinstance(created_after, datetime):
                raise TypeError("created_after must be datetime")
            self.created_after = _date_to_str(created_after, 'created_after')
        if item_count:
            if not isinstance(item_count, int):
                raise TypeError("item_count must be int")
            self.item_count = item_count


class TaskCommentRequest:
    """
        TaskCommentRequest
        
        Args:
            text (:obj:`str`, optional): Comment text
            action (:obj:`str`, optional): Activity action (finished/reopened)
            attachments (:obj:`list` of :obj:`str` or :obj:`models.entities.NewFile`, optional): List of files to attach to the task
            added_list_ids (:obj:`list` of :obj:`int`, optional): List of list identifiers to which you want to add the task
            removed_list_ids (:obj:`list` of :obj:`int`, optional): List of list identifiers from which you want to remove the task
            scheduled_date (:obj:`datetime`, optional): task scheduled date
            scheduled_datetime_utc (:obj:`datetime`, optional): task scheduled date with utc time
            cancel_schedule (:obj:`bool`, optional): Flag indicating that schedule should be cancelled. The task will be moved to the inbox
            spent_minutes (:obj:`int`, optional): Spent time in minutes
            subscribers_added (:obj:`list` of :obj:`models.entities.Person`, optional): List of subscribers to add to the task
            subscribers_removed (:obj:`list` of :obj:`models.entities.Person`, optional): List of subscribers to remove from the task
            subscribers_rerequested (:obj:`list` of :obj:`models.entities.Person`, optional): List of subscribers to rerequest for the task
            skip_satisfaction (:obj:`bool`, optional): Flag indicating that user satisfaction poll should be skipped
            skip_notification (:obj:`bool`, optional): Flag indicating that users notification should be skipped
            skip_auto_reopen (:obj:`bool`, optional): Flag indicating that task reopening should be skipped (only affects closed tasks)
            edit_comment_id (:obj:`int`, optional): Existing task comment id to be edited
            pin (:obj:`models.entities.TaskCommentPin`, optional): Pin or unpin an existing comment. Can only be combined with skip_notification and skip_auto_reopen.
        Args(Simple task comment):
            participants_added (:obj:`list` of :obj:`models.entities.Person`, optional): List of participants to add to the task
            participants_removed (:obj:`list` of :obj:`models.entities.Person`, optional): List of participants to remove from the task
            reassign_to (:obj:`models.entities.Person`, optional): new responsible for the task
            due (:obj:`datetime`, optional): task due date with time (either due_date or due can be used)
            due_date (:obj:`datetime`, optional): task due date (either due_date or due can be used)
            duration (:obj:`int`, optional): duration of the event in minutes (it can only be used with due)
            cancel_due (:obj:`bool`, optional): Flag indicating that due (due_date) should be cancelled. The due, due_date, duration will be set to null
            subject (:obj:`str`, optional): New task subject
        Args(Form task comment):
            approval_choice (:obj:`str`, optional): Approval choice (approved/rejected/acknowledged)
            approval_steps (:obj:`list` of :obj:`int`, optional): Indicates for which steps approval_choice must be applied. By default: current step
            field_updates (:obj:`list` of :obj:`models.entities.FormField`, optional): List of field values to update
            approvals_added (:obj:`list` of :obj:`list` of :obj:`models.entities.Person`, optional) List of approval steps to add to the task
            approvals_removed (:obj:`list` of :obj:`list` of :obj:`models.entities.Person`, optional) List of approval steps to remove from the task
            approvals_rerequested (:obj:`list` of :obj:`list` of :obj:`models.entities.Person`, optional) List of approval steps to rerequest for the task
            channel (:obj:`str` or :obj:`models.entities.Channel`) External channel to send notification (email, telegram, facebook, vk, viber, mobile_app, web_widget, instagram, private_channel, whats_app, sms, custom, max_messenger, head_hunter)
            integration_id (:obj:`int`, optional): Id of the external integration to be used with channel type = "custom"
    """

    def __init__(self, text=None, approval_choice=None, approval_steps=None, action=None,
                 attachments=None, field_updates=None, approvals_added=None,
                 participants_added=None, reassign_to=None, due=None, due_date=None,
                 duration=None, cancel_due=None, scheduled_date=None, scheduled_datetime_utc=None,
                 cancel_schedule=None, added_list_ids=None, removed_list_ids=None,
                 approvals_removed=None, approvals_rerequested=None, subscribers_added=None, subscribers_removed=None,
                 subscribers_rerequested=None, subject=None,
                 participants_removed=None, channel=None, spent_minutes=None,
                 skip_satisfaction = None, edit_comment_id = None, skip_notification = None,
                 skip_auto_reopen = None, integration_id = None, pin=None):
        if text:
            self.text = text
        if subject:
            self.subject = subject
        if approval_choice:
            if approval_choice not in ['approved', 'rejected', 'revoked', 'acknowledged']:
                raise TypeError(
                    'approval_choice can only be \'approved\', \'rejected\', \'acknowledged\', or \'revoked\'')
            self.approval_choice = approval_choice
        if action:
            if action not in ['finished', 'reopened']:
                raise TypeError('action can only be \'finished\' or \'reopened\'')
            self.action = action
        if reassign_to:
            if isinstance(reassign_to, entities.Person):
                self.reassign_to = reassign_to
            elif isinstance(reassign_to, int):
                self.reassign_to = entities.Person(id=reassign_to)
            else:
                self.reassign_to = entities.Person(email=reassign_to)
        if attachments:
            if not isinstance(attachments, list):
                raise TypeError('attachments must be a list')
            self.attachments = [attachment for attachment in attachments]
        if approvals_added:
            if not isinstance(approvals_added, list):
                raise TypeError('approvals_added must be a list')
            self.approvals_added = []
            for idx, approval_step in enumerate(approvals_added):
                if not isinstance(approval_step, list):
                    raise TypeError('approval_step must be a list of persons, person ids'
                                    ', or person emails')
                self.approvals_added.append([])
                for person in approval_step:
                    if isinstance(person, entities.Person):
                        self.approvals_added[idx].append(person)
                    elif isinstance(person, int):
                        self.approvals_added[idx].append(entities.Person(id=person))
                    else:
                        self.approvals_added[idx].append(entities.Person(email=person))
        if approvals_removed:
            if not isinstance(approvals_removed, list):
                raise TypeError('approvals_removed must be a list')
            self.approvals_removed = []
            for idx, approval_step in enumerate(approvals_removed):
                if not isinstance(approval_step, list):
                    raise TypeError('approval_step must be a list of persons, person ids'
                                    ', or person emails')
                self.approvals_removed.append([])
                for person in approval_step:
                    if isinstance(person, entities.Person):
                        self.approvals_removed[idx].append(person)
                    elif isinstance(person, int):
                        self.approvals_removed[idx].append(entities.Person(id=person))
                    else:
                        self.approvals_removed[idx].append(entities.Person(email=person))
        if approvals_rerequested:
            if not isinstance(approvals_rerequested, list):
                raise TypeError('approvals_rerequested must be a list')
            self.approvals_rerequested = []
            for idx, approval_step in enumerate(approvals_rerequested):
                if not isinstance(approval_step, list):
                    raise TypeError('approval_step must be a list of persons, person ids'
                                    ', or person emails')
                self.approvals_rerequested.append([])
                for person in approval_step:
                    if isinstance(person, entities.Person):
                        self.approvals_rerequested[idx].append(person)
                    elif isinstance(person, int):
                        self.approvals_rerequested[idx].append(entities.Person(id=person))
                    else:
                        self.approvals_rerequested[idx].append(entities.Person(email=person))
        if subscribers_added:
            if not isinstance(subscribers_added, list):
                raise TypeError('subscribers_added must be a list')
            self.subscribers_added = []
            for person in subscribers_added:
                if isinstance(person, entities.Person):
                    self.subscribers_added.append(person)
                elif isinstance(person, int):
                    self.subscribers_added.append(entities.Person(id=person))
                else:
                    self.subscribers_added.append(entities.Person(email=person))
        if subscribers_removed:
            if not isinstance(subscribers_removed, list):
                raise TypeError('subscribers_removed must be a list')
            self.subscribers_removed = []
            for person in subscribers_removed:
                if isinstance(person, entities.Person):
                    self.subscribers_removed.append(person)
                elif isinstance(person, int):
                    self.subscribers_removed.append(entities.Person(id=person))
                else:
                    self.subscribers_removed.append(entities.Person(email=person))
        if subscribers_rerequested:
            if not isinstance(subscribers_rerequested, list):
                raise TypeError('subscribers_rerequested must be a list')
            self.subscribers_rerequested = []
            for person in subscribers_rerequested:
                if isinstance(person, entities.Person):
                    self.subscribers_rerequested.append(person)
                elif isinstance(person, int):
                    self.subscribers_rerequested.append(entities.Person(id=person))
                else:
                    self.subscribers_rerequested.append(entities.Person(email=person))
        if participants_added:
            if not isinstance(participants_added, list):
                raise TypeError('participants_added must be a list')
            self.participants_added = []
            for person in participants_added:
                try:
                    int(person)
                    self.participants_added.append(entities.Person(id=person))
                except ValueError:
                    self.participants_added.append(entities.Person(email=person))
        if participants_removed:
            if not isinstance(participants_removed, list):
                raise TypeError('participants_removed must be a list')
            self.participants_removed = []
            for person in participants_removed:
                try:
                    int(person)
                    self.participants_removed.append(entities.Person(id=person))
                except ValueError:
                    self.participants_removed.append(entities.Person(email=person))
        if field_updates:
            self.field_updates = []
            for field_update in field_updates:
                if isinstance(field_update, entities.FormField):
                    self.field_updates.append(field_update)
                else:
                    if 'name' not in field_update and 'id' not in field_update:
                        raise TypeError('each field_update in field_updates '
                                        'must contain field id or name')
                    if 'value' not in field_update:
                        raise TypeError('each field_update in field_updates must '
                                        'contain field value')
                    self.field_updates.append(field_update)
        if due_date:
            if not isinstance(due_date, datetime):
                raise TypeError('due_date must be a date')
            self.due_date = datetime.strftime(due_date, constants.DATE_FORMAT)
        if due:
            if not isinstance(due, datetime):
                raise TypeError('due must be a date')
            self.due = datetime.strftime(due, constants.DATE_TIME_FORMAT)
        if duration:
            if not isinstance(duration, int):
                raise TypeError('duration must be an int')
            if not due:
                raise ValueError("duration can only be used with due")
            self.duration = duration
        if cancel_due:
            if not isinstance(cancel_due, bool):
                raise TypeError('cancel_due must be a bool')
            self.cancel_due = cancel_due
        if scheduled_date:
            if not isinstance(scheduled_date, datetime):
                raise TypeError('scheduled_date must be a date')
            self.scheduled_date = datetime.strftime(scheduled_date, constants.DATE_FORMAT)
            if hasattr(self, 'scheduled_datetime_utc'):
                delattr(self, 'scheduled_datetime_utc')
            if hasattr(self, 'cancel_schedule'):
                delattr(self, 'cancel_schedule')
        if cancel_schedule:
            if not isinstance(cancel_schedule, bool):
                raise TypeError('cancel_schedule must be a bool')
            self.cancel_schedule = cancel_schedule
            if hasattr(self, 'scheduled_datetime_utc'):
                delattr(self, 'scheduled_datetime_utc')
            if hasattr(self, 'scheduled_date'):
                delattr(self, 'scheduled_date')
        if scheduled_datetime_utc:
            if not isinstance(scheduled_datetime_utc, datetime):
                raise TypeError('scheduled_datetime_utc must be a date')
            self.scheduled_datetime_utc = datetime.strftime(scheduled_datetime_utc, constants.DATE_TIME_FORMAT)
            if hasattr(self, 'scheduled_date'):
                delattr(self, 'scheduled_date')
            if hasattr(self, 'cancel_schedule'):
                delattr(self, 'cancel_schedule')
        if added_list_ids:
            if not isinstance(added_list_ids, list):
                raise TypeError('added_list_ids must be a list of int')
            for item in added_list_ids:
                if not isinstance(item, int):
                    raise TypeError('added_list_ids must be a list of int')
            self.added_list_ids = added_list_ids
        if removed_list_ids:
            if not isinstance(removed_list_ids, list):
                raise TypeError('removed_list_ids must be a list of int')
            for item in removed_list_ids:
                if not isinstance(item, int):
                    raise TypeError('removed_list_ids must be a list of int')
            self.removed_list_ids = removed_list_ids
        if approval_steps:
            if not isinstance(approval_steps, list):
                raise TypeError('approval_steps must be a list of int')
            for item in approval_steps:
                if not isinstance(item, int):
                    raise TypeError('approval_steps must be a list of int')
            self.approval_steps = approval_steps
        if due and due_date:
            raise ValueError("either due_date or due can be set")
        if channel:
            if isinstance(channel, str):
                if channel not in ['email', 'telegram', 'facebook', 'vk', 'viber', 'instagram', 'private_channel', 'whats_app', 'mobile_app', 'web_widget', 'sms', 'custom', 'max_messenger', 'head_hunter']:
                    raise TypeError('channel must be correct')
                self.channel = entities.Channel(type=channel)
            elif isinstance(channel, entities.Channel):
                self.channel = channel
            else:
                raise TypeError('channel must be str or Channel obj')
        if integration_id is not None:
            if not isinstance(integration_id, int):
                raise TypeError('integration_id must be an int')
            if not hasattr(self, 'channel'):
                raise ValueError("integration_id can only be used with channel")
            if self.channel.type != 'custom':
                raise ValueError("integration_id can only be used with channel type = 'custom'")
            self.channel.integration_id = integration_id
        if spent_minutes:
            if not isinstance(spent_minutes, int):
                raise TypeError('spent_minutes must be an int')
            self.spent_minutes = spent_minutes
        if skip_satisfaction:
            if not isinstance(skip_satisfaction, bool):
                raise TypeError('skip_satisfaction must be bool')
            self.skip_satisfaction = skip_satisfaction
        if skip_notification:
            if not isinstance(skip_notification, bool):
                raise TypeError('skip_notification must be bool')
            self.skip_notification = skip_notification
        if edit_comment_id:
            if not isinstance(edit_comment_id, int):
                raise TypeError('edit_comment_id must be an int')
            self.edit_comment_id = edit_comment_id
        if skip_auto_reopen:
            if not isinstance(skip_auto_reopen, bool):
                raise TypeError('skip_auto_reopen must be bool')
            self.skip_auto_reopen = skip_auto_reopen
        if pin is not None:
            if not isinstance(pin, entities.TaskCommentPin):
                raise TypeError('pin must be an instance of models.entities.TaskCommentPin')
            self.pin = pin


class CommentDescription:
    """A task and the comment request to apply to it in a batch."""

    def __init__(self, task_id, comment, previous_note_id=None):
        self.task_id = task_id
        self.comment = comment
        if previous_note_id is not None:
            self.previous_note_id = previous_note_id


class MultipleTasksChangeRequest:
    """Comment on several tasks in one transaction."""

    def __init__(self, comments, no_tasks_in_response=False):
        self.comments = comments
        self.no_tasks_in_response = no_tasks_in_response


class AnnouncementCommentRequest:
    """
        AnnouncementCommentRequest
        
        Args:
            text (:obj:`str`, optional): Comment text
            attachments (:obj:`list` of :obj:`str` or :obj:`models.entities.NewFile`, optional): List of files to attach to the announcement
    """

    def __init__(self, text=None, attachments=None):
        if text:
            self.text = text
        if attachments:
            if not isinstance(attachments, list):
                raise TypeError('attachments must be a list')
            self.attachments = [attachment for attachment in attachments]

class CreateTaskRequest:
    """
        CreateTaskRequest
        
        Args:
            parent_task_id (:obj:`int`, optional): Parent task id
            attachments (:obj:`list` of :obj:`str` or :obj:`models.entities.NewFile`, optional): List of files to attach to the task
            list_ids (:obj:`list` of :obj:`int`, optional): List of list identifiers to which you want to add the task
            scheduled_date (:obj:`datetime`, optional): task scheduled date
            scheduled_datetime_utc (:obj:`datetime`, optional): task scheduled date with utc time
            subscribers (:obj:`list` of :obj:`models.entities.Person`, optional): List of task subscribers
        Args(Simple task):
            text (:obj:`str`): Task text. Required for a simple task
            subject (:obj:`str`, optional): Task subject
            due (:obj:`datetime`, optional): task due date with time (either due_date or due can be used)
            due_date (:obj:`datetime`, optional): task due date (either due_date or due can be used)
            duration (:obj:`int`, optional): duration of the event in minutes (it can only be used with due)
            responsible (:obj:`models.entities.Person`, optional): Responsible for the task
            participants (:obj:`list` of :obj:`models.entities.Person`, optional): List of task participants
        Args(Form task):
            form_id (:obj:`int`) Form template id. Required for a form task
            fields (:obj:`list` of :obj:`models.entities.FormField`, optional): List of field values
            approvals (:obj:`list` of :obj:`list` of :obj:`models.entities.Person`, optional) List of approval steps to add to the task
            fill_defaults (:obj:`bool`, optional): Flag indicating that task should be created with default values from the form template
    """

    def __init__(self, text=None, subject=None, parent_task_id=None,
                 due_date=None, form_id=None, attachments=None, responsible=None,
                 fields=None, approvals=None, subscribers=None, participants=None, list_ids=None,
                 due=None, duration=None, scheduled_date=None, scheduled_datetime_utc=None,
                 fill_defaults=None):
        if text:
            self.text = text
        if subject:
            self.subject = subject
        if parent_task_id:
            if not isinstance(parent_task_id, int):
                raise TypeError('parent_task_id must be an int')
            self.parent_task_id = parent_task_id
        if due_date:
            if not isinstance(due_date, datetime):
                raise TypeError('due_date must be a date')
            self.due_date = datetime.strftime(due_date, constants.DATE_FORMAT)
        if due:
            if not isinstance(due, datetime):
                raise TypeError('due must be a date')
            self.due = datetime.strftime(due, constants.DATE_TIME_FORMAT)
        if duration:
            if not isinstance(duration, int):
                raise TypeError('duration must be an int')
            self.duration = duration
        if scheduled_date:
            if not isinstance(scheduled_date, datetime):
                raise TypeError('scheduled_date must be a date')
            self.scheduled_date = datetime.strftime(scheduled_date, constants.DATE_FORMAT)
            if hasattr(self, 'scheduled_datetime_utc'):
                delattr(self, 'scheduled_datetime_utc')
        if scheduled_datetime_utc:
            if not isinstance(scheduled_datetime_utc, datetime):
                raise TypeError('scheduled_datetime_utc must be a date')
            self.scheduled_datetime_utc = datetime.strftime(scheduled_datetime_utc, constants.DATE_TIME_FORMAT)
            if hasattr(self, 'scheduled_date'):
                delattr(self, 'scheduled_date')
        if form_id:
            if not isinstance(form_id, int):
                raise TypeError('form_id must be int')
            self.form_id = form_id
        if attachments:
            if not isinstance(attachments, list):
                raise TypeError('attachments must be a list')
            self.attachments = [attachment for attachment in attachments]
        if responsible:
            if isinstance(responsible, entities.Person):
                self.responsible = responsible
            elif isinstance(responsible, int):
                self.responsible = entities.Person(id=responsible)
            else:
                self.responsible = entities.Person(email=responsible)
        if fields:
            self.fields = []
            for field in fields:
                if isinstance(field, entities.FormField):
                    self.fields.append(field)
                else:
                    if 'name' not in field and 'id' not in field:
                        raise TypeError('each field in fields '
                                        'must contain field id or name')
                    if 'value' not in field:
                        raise TypeError('each field in fields must '
                                        'contain field value')
                    self.fields.append(field)
        if approvals:
            if not isinstance(approvals, list):
                raise TypeError('approvals must be a list')
            self.approvals = []
            for idx, approval_step in enumerate(approvals):
                if not isinstance(approval_step, list):
                    raise TypeError('approval_step must be a list of persons, person ids'
                                    ', or person emails')
                self.approvals.append([])
                for person in approval_step:
                    if isinstance(person, entities.Person):
                        self.approvals[idx].append(person)
                    elif isinstance(person, int):
                        self.approvals[idx].append(entities.Person(id=person))
                    else:
                        self.approvals[idx].append(entities.Person(email=person))
        if subscribers:
            if not isinstance(subscribers, list):
                raise TypeError('subscribers must be a list')
            self.subscribers = []
            for person in subscribers:
                if isinstance(person, entities.Person):
                    self.subscribers.append(person)
                elif isinstance(person, int):
                    self.subscribers.append(entities.Person(id=person))
                else:
                    self.subscribers.append(entities.Person(email=person))
        if participants:
            if not isinstance(participants, list):
                raise TypeError('participants must be a list')
            self.participants = []
            for person in participants:
                try:
                    int(person)
                    self.participants.append(entities.Person(id=person))
                except ValueError:
                    self.participants.append(entities.Person(email=person))
        if list_ids:
            if not isinstance(list_ids, list):
                raise TypeError('list_ids must be a list of int')
            for item in list_ids:
                if not isinstance(item, int):
                    raise TypeError('list_ids must be a list of int')
            self.list_ids = list_ids
        if fill_defaults:
            if not isinstance(fill_defaults, bool):
                raise TypeError("fill_defaults must be a boolean")
            self.fill_defaults = fill_defaults

class CreateAnnouncementRequest:
    """
        CreateAnnouncementRequest
        
        Args:
            text (:obj:`str`): Task text. Required for an announcement
            attachments (:obj:`list` of :obj:`str` or :obj:`models.entities.NewFile`, optional): List of files to attach to the announcement
    """

    def __init__(self, text=None, attachments=None):
        if text:
            self.text = text

        if attachments:
            if not isinstance(attachments, list):
                raise TypeError('attachments must be a list')
            self.attachments = [attachment for attachment in attachments]

class AuthRequest:
    """
        AuthRequest

        Args:
            login (:obj:`str`): User's login (email)
            security_key (:obj:`str`): User's secret key
            person_id (:obj:`int`, optional): User's person Id
    """

    def __init__(self, login, security_key, person_id=None):

        if login:
            self.login = login
        if security_key:
            self.security_key = security_key
        if person_id:
            self.person_id = person_id


class SyncCatalogRequest:
    """
        SyncCatalogRequest
        
        Args:
            catalog_headers (:obj:`list` of :obj:`str` or :obj:`models.entities.CatalogHeader`): List of new catalog headers
            items (:obj:`list` of :obj:`models.entities.CatalogItem`, optional): List of new catalog items
            apply (:obj:`bool`, optional): Flag indicates if changes must be applied. By default false
    """

    def __init__(self, apply=None, catalog_headers=None, items=None):
        if apply:
            if not isinstance(apply, bool):
                raise TypeError('apply must be a bool')
            self.apply = apply
        if catalog_headers:
            self.catalog_headers = _get_catalog_headers(catalog_headers)
        if items:
            self.items = _get_catalog_items(items)


class CreateCatalogRequest:
    """
        CreateCatalogRequest
        
        Args:
            name (:obj:`str`): Catalog name
            catalog_headers (:obj:`list` of :obj:`str`): List of catalog headers
            items (:obj:`list` of :obj:`models.entities.str` or :obj:`models.entities.CatalogHeader`, optional): List of catalog items
    """

    def __init__(self, name=None, catalog_headers=None, items=None, source_type=None):
        if name:
            if not isinstance(name, str):
                raise TypeError('name must be a str')
            self.name = name
        if catalog_headers:
            self.catalog_headers = _get_catalog_headers(catalog_headers)
        if items:
            self.items = _get_catalog_items(items)
        if source_type:
            self.source_type = source_type

class UpdateCatalogItemsRequest:
    """
        UpdateCatalogItemsRequest
        
        Args:
            upsert (:obj:`list` of :obj:`models.entities.CatalogItem`, optional): List of catalog items
            delete (:obj:`list` of :obj:`str`, optional): List of catalog item keys
    """

    def __init__(self, upsert=None, delete=None):
        if upsert:
            self.upsert = _get_catalog_items(upsert)
        if delete:
            if not isinstance(delete, list):
                raise TypeError('delete must be a list of str')
            for item in delete:
                if not isinstance(item, str):
                    raise TypeError('delete must be a list of str')
            self.delete = delete


class CalendarRequest:
    """
    CalendarRequest

    Args:
        start_date_utc (:obj:`datetime`): Tasks from datetime
        end_date_utc (:obj:`datetime`): Tasks to datetime
        item_count (:obj:`int`): Max count of tasks (<= 100), default 50
        all_accessed_tasks (:obj:`bool`):  Return all accessed to user tasks (from all accessed forms)
        filter_mask (:obj:`int`): Bit mask (filter by). 0b1000 with reminded, 0b0100 with DueForCurrentStep, 0b0010 with DueDate, 0b0001 with Due. (default: 0b0111)
        include_meetings (:obj:`bool`): Include meetings
    """

    def __init__(self, start_date_utc, end_date_utc, item_count=50, all_accessed_tasks=False, filter_mask=0b0111, include_meetings=False):
        if not isinstance(start_date_utc, datetime):
            raise TypeError("start_date_utc must be datetime")
        if not isinstance(end_date_utc, datetime):
            raise TypeError("end_date_utc must be datetime")
        if not isinstance(item_count, int):
            raise TypeError("item_count must be int")
        if not isinstance(all_accessed_tasks, bool):
            raise TypeError("all_accessed_tasks must be bool")
        if not isinstance(filter_mask, int):
            raise TypeError("filter_mask must be int")
        if not isinstance(include_meetings, bool):
            raise TypeError("include_meetings must be bool")

        self.start_date_utc = start_date_utc
        self.end_date_utc = end_date_utc
        self.start_date_utc_str = _date_to_str(start_date_utc, 'start_date_utc')
        self.end_date_utc_str = _date_to_str(end_date_utc, 'end_date_utc')
        self.item_count = item_count
        self.all_accessed_tasks = all_accessed_tasks
        self.filter_mask = filter_mask
        self.include_meetings = include_meetings

class CreateBotRequest:
    """
        CreateBotRequest

        Args:
            name (:obj:`str`): Bot name
            hook_url (:obj:`str`, optional): Bot webhook URL
            external_id (:obj:`str`, optional): Bot identifier in an external system
            add_supervisors (:obj:`list` of :obj:`int`, optional): Person ids to assign as initial supervisors
            type (:obj:`str`, optional): Bot type, 'webhook' by default or 'ai'
            prompt (:obj:`str`, optional): AI bot prompt
            execution_delay_seconds (:obj:`int`, optional): AI bot execution delay in seconds
            allow_write_to_external_channels (:obj:`bool`, optional): Whether the AI bot can write to external channels
    """

    def __init__(self, name, hook_url=None, external_id=None, add_supervisors=None,
                 type=None, prompt=None, execution_delay_seconds=None,
                 allow_write_to_external_channels=None):
        self.name = name
        if hook_url is not None:
            self.hook_url = hook_url
        if external_id is not None:
            self.external_id = external_id
        if add_supervisors is not None:
            self.add_supervisors = add_supervisors
        if type is not None:
            self.type = type
        if prompt is not None:
            self.prompt = prompt
        if execution_delay_seconds is not None:
            self.execution_delay_seconds = execution_delay_seconds
        if allow_write_to_external_channels is not None:
            self.allow_write_to_external_channels = allow_write_to_external_channels


class UpdateBotRequest:
    """
        UpdateBotRequest

        Args:
            name (:obj:`str`, optional): Bot name
            hook_url (:obj:`str`, optional): Bot webhook URL
            is_enabled (:obj:`bool`, optional): Whether the bot is enabled
            bot_settings (:obj:`str`, optional): Bot settings
            description (:obj:`str`, optional): Bot description
            rights (:obj:`int`, optional): Bot rights flags
            send_only_last_comment (:obj:`bool`, optional): Whether the webhook receives only the last comment
            locale (:obj:`str`, optional): Bot locale
            time_zone_offset (:obj:`int`, optional): Bot time zone offset
            add_supervisors (:obj:`list` of :obj:`int`, optional): Person ids to add as supervisors
            remove_supervisors (:obj:`list` of :obj:`int`, optional): Person ids to remove from the supervisors list
            prompt (:obj:`str`, optional): AI bot prompt
            execution_delay_seconds (:obj:`int`, optional): AI bot execution delay in seconds
            allow_write_to_external_channels (:obj:`bool`, optional): Whether the AI bot can write to external channels
    """

    def __init__(self, name=None, hook_url=None, is_enabled=None, bot_settings=None,
                 description=None, rights=None, send_only_last_comment=None, locale=None,
                 time_zone_offset=None, add_supervisors=None, remove_supervisors=None,
                 prompt=None, execution_delay_seconds=None, allow_write_to_external_channels=None):
        fields = {
            'name': name,
            'hook_url': hook_url,
            'is_enabled': is_enabled,
            'bot_settings': bot_settings,
            'description': description,
            'rights': rights,
            'send_only_last_comment': send_only_last_comment,
            'locale': locale,
            'time_zone_offset': time_zone_offset,
            'add_supervisors': add_supervisors,
            'remove_supervisors': remove_supervisors,
            'prompt': prompt,
            'execution_delay_seconds': execution_delay_seconds,
            'allow_write_to_external_channels': allow_write_to_external_channels,
        }
        for field, value in fields.items():
            if value is not None:
                setattr(self, field, value)


class DeleteBotRequest:
    """
        DeleteBotRequest

        Args:
            task_receiver_id (:obj:`int`): Id of the person to receive the bot's tasks
    """

    def __init__(self, task_receiver_id):
        self.task_receiver_id = task_receiver_id


class CreateRoleRequest:
    """
        CreateRoleRequest
        
        Args:
            name (:obj:`str`): Role name
            members (:obj:`list` of :obj:`int`): List of role member ids
    """

    def __init__(self, name=None, members=None):
        if name:
            self.name = name
        if members:
            self.member_add = members

class DeleteRoleRequest:
    """
        DeleteRoleRequest
        
        Args:
            task_receiver_id (:obj:`int`): Task receiver id
    """

    def __init__(self, task_receiver_id=None):
        if task_receiver_id:
            self.task_receiver_id = task_receiver_id

class UpdateRoleRequest:
    """
        UpdateRoleRequest
        
        Args:
            name (:obj:`str`, optional): Role name
            added_members (:obj:`list` of :obj:`int`, optional): List of new role members
            removed_members (:obj:`list` of :obj:`int`, optional):  List of role members to remove
            banned (:obj:`bool`, optional): should we ban or unban role
    """

    def __init__(self, name=None, added_members=None, removed_members=None, banned=None):
        if name:
            self.name = name
        if added_members:
            self.member_add = added_members
        if removed_members:
            self.memebr_remove = removed_members
        if banned is not None:
            self.banned = banned

class CreateMemberRequest(entities.Person):
    """
        CreateMemberRequest
        
        Args:
            :obj:`models.entities.Person`
    """

    def __init__(self, **kwargs):
        super(CreateMemberRequest, self).__init__(**kwargs)

class UpdateMemberRequest(entities.Person):
    """
        UpdateMemberRequest
        
        Args:
            :obj:`models.entities.Person`
    """

    def __init__(self, **kwargs):
        super(UpdateMemberRequest, self).__init__(**kwargs)

class SetAvatarRequest:
    """
        SetAvatarRequest
        
        Args:
            guid (:obj:`str`): Uploaded file guid
            external_avatar_id (:obj:`int`) Persons external avatar ID
    """

    def __init__(self, guid, external_avatar_id=None):
        self.guid = guid
        self.external_avatar_id = external_avatar_id


def _get_catalog_headers(catalog_headers):
    if not isinstance(catalog_headers, list):
        raise TypeError('catalog_headers must be a list of str')

    headers = []
    for item in catalog_headers:
        if isinstance(item, entities.CatalogHeader):
            headers.append(item.name)
        elif isinstance(item, str):
            headers.append(item)
        else:
            raise TypeError('list_ids must be a list of str or models.entities.CatalogHeader')
    return headers


def _get_catalog_items(catalog_items):
    if not isinstance(catalog_items, list):
        raise TypeError('catalog_items must be a list')

    items = []
    for item in catalog_items:
        try:
            items.append(entities.CatalogItem.fromliststr(item))
        except TypeError:
            if not isinstance(item, entities.CatalogItem):
                raise TypeError('catalog_items must be a list of str or models.entities.CatalogItems')
            items.append(item)
    return items


def _date_to_str(str_date, property_name):
    if not isinstance(str_date, datetime):
        raise TypeError('{} must be a date'.format(property_name))
    return datetime.strftime(str_date, constants.DATE_TIME_FORMAT)


class ChangePermissionsRequest:
    """
    ChangePermissionsRequest

    Args:
        permissions (:obj:`dict` of :obj:`int` as key and :obj:`string` as value): dictionary of form permissions by person id, where value is one of the permission levels (none, member, manager, administrator)
    """

    def __init__(self, permissions):
        if not isinstance(permissions, dict):
            raise TypeError("permissions must be dict")
        self.permissions = permissions


class CreateKnowledgeBaseEntityRequest:
    """
    CreateKnowledgeBaseEntityRequest

    Args:
        type (:obj:`str`): Entity type ('article' or 'topic')
        title (:obj:`str`): Entity title
        body (:obj:`str`, optional): Entity body in markdown format (required for articles)
        parent_topic_id (:obj:`str`, optional): Parent topic id
    """

    def __init__(self, type, title, body=None, parent_topic_id=None):
        self.type = type
        self.title = title
        self.body = body
        self.parent_topic_id = parent_topic_id


class UpdateKnowledgeBaseEntityRequest:
    """
    UpdateKnowledgeBaseEntityRequest

    Args:
        title (:obj:`str`, optional): New entity title
        body (:obj:`str`, optional): New entity body in markdown format
        parent_topic_id (:obj:`str`, optional): New parent topic id
        parent_topic_id_changed (:obj:`bool`, optional): Set to True if parent_topic_id is being changed
    """

    def __init__(self, title=None, body=None, parent_topic_id=None, parent_topic_id_changed=None):
        self.title = title
        self.body = body
        self.parent_topic_id = parent_topic_id
        self.parent_topic_id_changed = parent_topic_id_changed


class UpdateKnowledgeBasePermissionsRequest:
    """
    UpdateKnowledgeBasePermissionsRequest

    Args:
        inherit (:obj:`bool`, optional): Whether to inherit permissions from parent
        readers (:obj:`list` of :obj:`int`, optional): List of person ids with read access
        editors (:obj:`list` of :obj:`int`, optional): List of person ids with write access
    """

    def __init__(self, inherit=None, readers=None, editors=None):
        self.inherit = inherit
        self.readers = readers
        self.editors = editors
